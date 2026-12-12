"""First startup and an interrupted checkout use the same downloaded entry."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class BootstrapTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=Path.cwd())
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.source = self.root / 'origin'
        self.source.mkdir()
        self.git(self.source, 'init', '-q', '-b', 'research-test')
        self.git(self.source, 'config', 'user.name', 'Test')
        self.git(self.source, 'config', 'user.email', 'test@example.invalid')
        self.bootstrap = Path(__file__).resolve().parents[1] / 'work.py'
        shutil.copy2(self.bootstrap, self.source / 'work.py')
        (self.source / 'README.md').write_text('Original research entry.\n')
        for path in ('archives/customer-attraction/README.md', 'prompts/research-runtime.md',
                     'tools/research_runtime.py'):
            fixture = self.source / path
            fixture.parent.mkdir(parents=True, exist_ok=True)
            fixture.touch()
        self.git(self.source, 'add', '.')
        self.git(self.source, 'commit', '-qm', 'Initial research fixture')
        self.remote = self.root / 'remote.git'
        self.git(self.root, 'clone', '-q', '--bare', str(self.source), str(self.remote))
        self.clone = self.root / 'restored'

    def git(self, cwd, *args):
        result = subprocess.run(['git', *args], cwd=cwd, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.strip()

    def start(self, *extra, actor='Boss2', save='customer-attraction'):
        identity = ['--actor', actor] if actor else []
        archive = ['--save', save] if save is not None else []
        return subprocess.run([sys.executable, str(self.bootstrap), '--repo', str(self.clone),
            'start', *identity, '--role', 'boss', *archive,
            '--remote', str(self.remote), '--branch', 'research-test', *extra], cwd=self.root,
            capture_output=True, text=True, timeout=30)

    def interrupted(self):
        self.git(self.root, 'clone', '-q', '--no-checkout', str(self.remote), str(self.clone))
        self.git(self.clone, 'config', 'wcg.bootstrapCheckout', self.git(self.clone, 'rev-parse', 'HEAD'))

    def test_downloaded_entry_restores_complete_checkout_and_hands_off(self):
        result = self.start()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)['actor'], 'Boss2')
        self.assertEqual((self.clone / 'work.py').read_bytes(), self.bootstrap.read_bytes())
        self.assertEqual(self.git(self.clone, 'diff', '--name-only'), '')

    def test_handoff_survives_a_public_cli_rename(self):
        current = self.source / 'work.py'
        current.write_text(current.read_text().replace(
            'start_parser.add_argument("--role", choices=tuple(ROLE_PROMPTS))',
            'start_parser.add_argument("--research-role", dest="role", choices=tuple(ROLE_PROMPTS))'))
        self.git(self.source, 'commit', '-qam', 'Rename a public CLI flag')
        self.git(self.source, 'push', '-q', str(self.remote), 'research-test')
        result = self.start()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)['role'], 'boss')

    def test_legacy_default_is_accepted_and_active_board_requests_are_rejected(self):
        rejected = self.start('--board-limit', '1')
        self.assertIn('公屏已退役', rejected.stderr)
        self.assertFalse(self.clone.exists())
        compatible = self.start('--board-limit', '0')
        self.assertEqual(compatible.returncode, 0, compatible.stderr)

    def test_failed_first_transfer_leaves_target_empty_and_same_command_retries(self):
        self.clone.mkdir()
        offline = self.root / 'offline.git'
        self.remote.rename(offline)
        broken = self.start()
        self.assertNotEqual(broken.returncode, 0)
        self.assertEqual(list(self.clone.iterdir()), [])
        offline.rename(self.remote)
        recovered = self.start()
        self.assertEqual(recovered.returncode, 0, recovered.stderr)

    def test_bad_archive_does_not_bind_actor_or_save(self):
        result = self.start('--save', 'typo')
        self.assertIn('archives/typo/README.md', result.stderr)
        result = self.start(actor='Boss3')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)['actor'], 'Boss3')

    def test_first_start_never_guesses_an_archive(self):
        result = self.start(save=None)
        self.assertIn('明确的 --save ID', result.stderr)
        self.assertFalse(self.clone.exists())

    def test_create_new_archive_and_retry_the_same_start(self):
        first = self.start('--create-archive', save='new-topic')
        self.assertEqual(first.returncode, 0, first.stderr)
        result = json.loads(first.stdout)
        self.assertEqual(result['archive_scope'], 'archives/new-topic')
        self.assertTrue(result['archive_created'])
        self.assertEqual(result['workspace']['path'], 'archives/new-topic/workspaces/Boss2')
        retry = self.start('--create-archive', save='new-topic')
        self.assertEqual(retry.returncode, 0, retry.stderr)
        self.assertFalse(json.loads(retry.stdout)['archive_created'])

    def test_create_child_requires_an_existing_parent_and_does_not_reuse_an_existing_name(self):
        occupied = self.start('--create-archive')
        self.assertIn('存档已存在', occupied.stderr)
        missing = self.start('--create-archive', '--subarchive', 'new-child', save='missing-parent')
        self.assertIn('父存档', missing.stderr)
        created = self.start('--create-archive', '--subarchive', 'new-child')
        self.assertEqual(created.returncode, 0, created.stderr)
        child = json.loads(created.stdout)
        self.assertEqual(child['archive_scope'], 'archives/customer-attraction/subarchives/new-child')
        self.assertEqual(child['workspace']['path'], child['archive_scope'] + '/workspaces/Boss2')

    def test_saved_identity_and_untracked_journal_survive_an_update(self):
        first = self.start()
        self.assertEqual(first.returncode, 0, first.stderr)
        personal = self.clone / json.loads(first.stdout)['workspace']['path']
        draft = personal / 'journal.md'
        draft.write_text('Continue the original argument.\n')
        with (self.source / 'work.py').open('a') as stream:
            stream.write('\n# Updated downstream launcher.\n')
        self.git(self.source, 'commit', '-qam', 'Update the remote entry')
        self.git(self.source, 'push', '-q', str(self.remote), 'research-test')
        continued = self.start(actor=None)
        self.assertEqual(continued.returncode, 0, continued.stderr)
        self.assertEqual(draft.read_text(), 'Continue the original argument.\n')
        self.assertEqual((self.clone / 'work.py').read_bytes(), (self.source / 'work.py').read_bytes())

    def test_interrupted_checkout_recovers_without_overwriting_an_untracked_draft(self):
        self.interrupted()
        draft = self.clone / 'draft.md'
        draft.write_text('Unfinished original mathematics.\n')
        result = self.start()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((self.clone / 'work.py').exists())
        self.assertEqual(draft.read_text(), 'Unfinished original mathematics.\n')

    def test_changed_existing_file_is_preserved_and_not_silently_treated_as_clean(self):
        self.interrupted()
        draft = self.clone / 'README.md'
        draft.write_text('A useful local change after interruption.\n')
        result = self.start()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('已保留', result.stderr)
        self.assertEqual(draft.read_text(), 'A useful local change after interruption.\n')

    def run_open(self, *options):
        return subprocess.run([sys.executable, str(self.bootstrap), '--repo', str(self.clone),
                               'open', '--remote', str(self.remote), *options],
                              capture_output=True, text=True, timeout=30)

    def open_checkout(self, *options):
        result = self.run_open(*options)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_open_requires_a_branch_before_creating_a_checkout(self):
        self.git(self.source, 'push', '-q', str(self.remote), 'HEAD:refs/heads/rebuild/research-v2')
        result = self.run_open()
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn('--branch', result.stderr)
        self.assertFalse(self.clone.exists())

    def test_open_reuses_the_current_branch_of_an_existing_checkout(self):
        self.git(self.root, 'clone', '-q', str(self.remote), str(self.clone))
        opened = self.open_checkout()
        self.assertEqual(opened['branch'], 'research-test')
        self.assertEqual(self.git(self.clone, 'config', 'wcg.branch'), 'research-test')

        draft = self.clone / 'README.md'
        draft.write_text('Keep this draft.\n')
        other = self.run_open('--branch', 'another-project')
        self.assertEqual(other.returncode, 2, other.stderr)
        self.assertIn('自己的 --repo', other.stderr)
        self.assertEqual(self.git(self.clone, 'branch', '--show-current'), 'research-test')
        self.assertEqual(draft.read_text(), 'Keep this draft.\n')

    def prepare_branch_base(self):
        self.git(self.source, 'push', '-q', str(self.remote), 'HEAD:refs/heads/main')
        shutil.copy2(self.bootstrap.parent / 'tools/checkpoint.py', self.source / 'tools/checkpoint.py')
        (self.source / 'inherited.md').write_text('Present on the selected base only.\n')
        self.git(self.source, 'add', 'inherited.md', 'tools/checkpoint.py')
        self.git(self.source, 'commit', '-qm', 'Prepare the selected branch base')
        self.git(self.source, 'push', '-q', str(self.remote), 'research-test')
        return self.git(self.source, 'rev-parse', 'HEAD')

    def publish_new_branch(self):
        return subprocess.run([sys.executable, str(self.bootstrap), '--repo', str(self.clone),
                               'checkpoint', '--create-branch', 'README.md', '-m', 'First task note'],
                              capture_output=True, text=True, timeout=30)

    def test_new_branch_can_be_reopened_and_published_from_its_selected_base(self):
        base = self.prepare_branch_base()
        opened = self.open_checkout('--branch', 'new-project', '--from', 'research-test')
        self.assertEqual(opened['branch'], 'new-project')
        self.assertEqual(opened['head'], base)
        self.assertIsNone(opened['remote_tip'])
        self.assertEqual(self.git(self.clone, 'ls-remote', 'origin', 'refs/heads/new-project'), '')
        draft = self.clone / 'README.md'
        draft.write_text('Work in progress.\n')
        self.assertEqual(self.open_checkout()['branch'], 'new-project')
        self.assertEqual(draft.read_text(), 'Work in progress.\n')
        self.git(self.source, 'commit', '--allow-empty', '-qm', 'Advance the source branch')
        self.git(self.source, 'push', '-q', str(self.remote), 'research-test')

        result = self.publish_new_branch()
        self.assertEqual(result.returncode, 0, result.stderr)
        published = json.loads(result.stdout)
        self.assertEqual(published['status'], 'pushed')
        self.assertEqual(published['outgoing_files'], ['README.md'])
        self.assertEqual(self.open_checkout('--sync')['remote_tip'], published['remote_tip'])

    def test_new_branch_never_takes_over_an_existing_remote_name(self):
        base = self.prepare_branch_base()
        duplicate = self.run_open('--branch', 'research-test', '--from', 'main')
        self.assertEqual(duplicate.returncode, 2, duplicate.stderr)
        self.assertIn('目标分支已在远端', duplicate.stderr)
        self.assertFalse(self.clone.exists())

        self.open_checkout('--branch', 'new-project', '--from', 'research-test')
        (self.clone / 'README.md').write_text('Keep this local commit.\n')
        self.git(self.source, 'push', '-q', str(self.remote), 'HEAD:refs/heads/new-project')
        refused = self.publish_new_branch()
        self.assertNotEqual(refused.returncode, 0)
        self.assertIn('already exists remotely', refused.stderr)
        self.assertEqual(self.git(self.clone, 'show', 'HEAD:README.md'), 'Keep this local commit.')
        self.assertEqual(self.git(self.remote, 'rev-parse', 'refs/heads/new-project'), base)

    def test_open_only_hydrates_requested_paths_and_retains_local_work(self):
        filename = 'archives/customer-attraction/a [draft]*.md'
        (self.source / filename).write_text('Original notes.\n')
        self.git(self.source, 'add', '--', filename)
        self.git(self.source, 'commit', '-qm', 'Add a path with literal glob characters')
        self.git(self.source, 'push', '-q', str(self.remote), 'research-test')

        first = self.open_checkout('--branch', 'research-test')
        self.assertTrue(first['sparse'])
        self.assertIn('README.md', first['entries'])
        self.assertEqual(self.git(self.clone, 'config', '--get-regexp', r'^wcg\.'),
                         'wcg.branch research-test')
        self.assertFalse((self.clone / 'archives').exists())
        local = self.clone / 'README.md'
        local.write_text('Draft kept in unfinished work.\n')

        hydrated = self.open_checkout('--path', filename)
        self.assertTrue(hydrated['sparse'])
        self.assertEqual((self.clone / filename).read_text(), 'Original notes.\n')
        archive = self.clone / 'archives/customer-attraction/README.md'
        self.assertFalse(archive.exists())
        complete = self.open_checkout('--full')
        self.assertFalse(complete['sparse'])
        self.assertTrue(archive.is_file())
        self.assertEqual(local.read_text(), 'Draft kept in unfinished work.\n')

    def test_open_syncs_and_checkpoints_explicit_paths_without_a_boss(self):
        shutil.copy2(self.bootstrap.parent / 'tools/checkpoint.py', self.source / 'tools/checkpoint.py')
        self.git(self.source, 'add', 'tools/checkpoint.py')
        self.git(self.source, 'commit', '-qm', 'Use the real checkpoint tool')
        self.git(self.source, 'push', '-q', str(self.remote), 'research-test')
        first = self.open_checkout('--branch', 'research-test')
        self.assertTrue((self.clone / 'tools/checkpoint.py').is_file())

        (self.source / 'AGENTS.md').write_text('Keep one set of root rules.\n')
        self.git(self.source, 'add', 'AGENTS.md')
        self.git(self.source, 'commit', '-qm', 'Update rules')
        self.git(self.source, 'push', '-q', str(self.remote), 'research-test')
        self.assertEqual(self.open_checkout()['head'], first['head'])
        updated = self.open_checkout('--sync')
        self.assertIn('AGENTS.md', updated['entries'])
        self.assertNotEqual(updated['head'], first['head'])

        draft = self.clone / 'README.md'
        draft.write_text('Save a reusable draft.\n')
        result = subprocess.run([sys.executable, str(self.bootstrap), '--repo', str(self.clone),
                                 'checkpoint', 'README.md', '--local-only', '-m', 'Save progress'],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        snapshot = json.loads(result.stdout)
        self.assertEqual(snapshot['files'], ['README.md'])
        self.assertEqual(snapshot['status'], 'local-only')


if __name__ == '__main__':
    unittest.main()
