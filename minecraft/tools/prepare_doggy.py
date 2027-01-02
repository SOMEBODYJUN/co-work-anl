"""Materialize the pinned, audio-free DTN source in a private build directory.

Only Git metadata is requested before sparse checkout. Never fetch an upstream
distribution archive, release jar, sound file or Gradle wrapper.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

REMOTE = 'https://github.com/DashieDev/DoggyTalentsNext.git'
BRANCH = '1.21-master'
REVISION = '2066dc225aa02829b7eccc7e7f1c3b039b0d36a2'
VERSION = '1.19.4'
SOURCE_SHA256 = 'cf1a3fb158a3ac5a60ea0d156969b6c07037e57a1e14cf9eb4940f56c3986180'
PREPARED_SHA256 = 'e87afe0c0ac7852cd77449454cb6af56bce2ecb6a669c2744dd3b139b20f8154'
ALLOWED = {'.java', '.json', '.png', '.cfg', '.mcmeta', '.toml'}
PATTERNS = '''/src/*
!/src/main/resources/assets/doggytalents/sounds/
!*.ogg
!/src/generated/resources/.cache/
/LICENSE.txt
/README.md
/build.gradle
/gradle.properties
'''


def tree_digest(root: Path) -> str:
    if root.is_symlink():
        raise RuntimeError('Refusing linked DTN source directory')
    result = hashlib.sha256()
    for path in sorted(root.rglob('*')):
        if path.is_symlink():
            raise RuntimeError(f'Unexpected link in DTN tree: {path}')
        if not path.is_file():
            continue
        result.update(path.relative_to(root).as_posix().encode('utf-8') + b'\0')
        result.update(hashlib.sha256(path.read_bytes()).digest())
    return result.hexdigest()


def checkout(root: Path) -> None:
    environment = os.environ.copy()
    ca = Path('/opt/codex/browser-runtime/acs-proxy-ca-bundle.pem')
    if ca.is_file():
        environment['GIT_SSL_CAINFO'] = str(ca)
    environment['GIT_TERMINAL_PROMPT'] = '0'

    def git(*args, trace=False):
        result = subprocess.run(
            ['git', '-c', 'protocol.version=2', '-c', 'core.autocrlf=false', *args],
            cwd=root, env={**environment, 'GIT_TRACE_PACKET': '1' if trace else '0'},
            text=True, stdout=subprocess.PIPE,
            stderr=subprocess.PIPE if trace else None, check=True, timeout=180)
        return result.stderr if trace else result.stdout

    # git otherwise silently falls back to retrieving all blobs on older servers.
    info = git('ls-remote', '--heads', REMOTE, BRANCH, trace=True)
    if not re.search(r'git< fetch=[^\n]*\bfilter\b', info):
        raise RuntimeError('DTN upstream did not offer filtered Git access')
    # Keep HEAD unborn until the pinned tree has been inspected. Enabling
    # sparsity on a branch checkout could first materialize a later revision.
    git('init', '--quiet')
    git('remote', 'add', 'origin', REMOTE)
    git('config', '--local', 'remote.origin.promisor', 'true')
    git('config', '--local', 'remote.origin.partialclonefilter', 'blob:none')
    git('fetch', '--no-tags', '--depth=1', '--filter=blob:none', 'origin', REVISION)
    if git('rev-parse', 'FETCH_HEAD').strip() != REVISION:
        raise RuntimeError('DTN pinned commit mismatch')
    paths = git('ls-tree', '-r', '--name-only', REVISION, '--', 'src/').splitlines()
    for name in paths:
        if name.startswith('src/generated/resources/.cache/'):
            continue
        if name.endswith('.ogg') and name.startswith('src/main/resources/assets/doggytalents/sounds/'):
            continue
        if Path(name).suffix.lower() not in ALLOWED:
            raise RuntimeError(f'Unexpected DTN file type: {name}')
    git('config', '--local', 'core.sparseCheckout', 'true')
    git('config', '--local', 'core.sparseCheckoutCone', 'false')
    (root / '.git/info/sparse-checkout').write_text(PATTERNS)
    git('checkout', '--detach', REVISION)
    shutil.rmtree(root / '.git')
    if tree_digest(root) != SOURCE_SHA256:
        raise RuntimeError('DTN sparse source digest mismatch')


def patch(path: Path, old: str, new: str) -> None:
    text = path.read_text()
    if text.count(old) != 1:
        raise RuntimeError(f'DTN patch context not unique in {path.name}')
    path.write_text(text.replace(old, new))


def adapt(root: Path) -> None:
    base = root / 'src/main/java/doggytalents'
    dog = base / 'common/entity/Dog.java'
    # Scoreboard tags live on the server. Replicated vanilla leash state on the
    # client is necessary for the knot, detach interaction, and actual rope.
    patch(dog, '''    public boolean canHaveALeashAttachedToIt() {
        return false;
    }

    @Override
    public void setLeashedTo(Entity p_21464_, boolean p_21465_) {
        return;
    }

    @Override
    public boolean isLeashed() {
        return false;
    }

    @Override
    @Nullable
    public Entity getLeashHolder() {
        return null;
    }''', '''    public boolean canHaveALeashAttachedToIt() {
        return (this.level().isClientSide || this.getTags().contains("pineapple_companion"))
            && super.canHaveALeashAttachedToIt();
    }''')
    patch(base / 'client/entity/render/DogRenderer.java',
          'if (ConfigHandler.CLIENT.BLOCK_THIRD_PARTY_NAMETAG.get()) {\n            MobRenderer_render(dog,',
          'if (!dog.isLeashed() && ConfigHandler.CLIENT.BLOCK_THIRD_PARTY_NAMETAG.get()) {\n            MobRenderer_render(dog,')

    # DTN's forceStopAllGoal() only traverses movement goals. Old target goals
    # can clear a new tactical order in their next stop() unless stopped first.
    patch(base / 'common/entity/ai/DogAiManager.java',
          '    public void forceStopAllGoal() {',
          '''    public void stopPineappleCombat() {
        for (var goal : this.targetGoals) {
            if (goal.isRunning()) stopGoal(goal);
        }
        for (var goal : this.goals) {
            if (goal.isRunning() && (goal.getGoal() instanceof DogMeleeAttackGoal
                || goal.getGoal() instanceof DogRangedAttackGoal)) stopGoal(goal);
        }
        invalidateNotRunningFlags();
        dog.setTarget(null);
        dog.setLastHurtByMob(null);
        dog.dogAttackManager.onTargetChange();
        dog.dogAttackManager.setDogFarChasingTarget(false);
        dog.getNavigation().stop();
        dog.breakMoveControl();
    }

    public void forceStopAllGoal() {''')

    patch(root / 'src/main/resources/META-INF/neoforge.mods.toml',
          'license="GNU LGPLv3"',
          'license="Mixed: LGPL-3.0 and All Rights Reserved. See README.md"')
    # No audio references to missing files. Keep registered event IDs and
    # subtitles stable for existing saved items and DTN resource consumers.
    sounds = root / 'src/main/resources/assets/doggytalents/sounds.json'
    entries = json.loads(sounds.read_text())
    for entry in entries.values():
        entry['sounds'] = []
    sounds.write_text(json.dumps(entries, indent=2) + '\n')
    shutil.copyfile('/usr/share/common-licenses/GPL-3', root / 'COPYING.txt')
    (root / 'PINEAPPLE-CHANGES.txt').write_text(
        f'Doggy Talents Next {VERSION}, by dashiedev, mashxp and contributors.\n'
        f'Upstream {REMOTE} at {REVISION}.\n'
        'Mixed licensing. The upstream README reserves rights to DTN-exclusive\n'
        'features and assets. Local use only. No redistribution permission implied.\n'
        'See README.md, LICENSE.txt and COPYING.txt.\n'
        'Modified for Pineapple Workstation, 2027-01-02.\n'
        'No audio assets. Sound events are silent. Vanilla leashing enabled for\n'
        'the marked companion. Use vanilla renderer while leashed and allow\n'
        'immediate termination of DTN combat and target goals. Compiled as a\n'
        'separate, replaceable mod with NeoForge 21.1.269 / ModDevGradle.\n'
        'See minecraft/tools/prepare_doggy.py and minecraft/mod/build.gradle.\n')


def prepare(state: Path, offline: bool = False) -> Path:
    state = Path(state).resolve()
    state.mkdir(parents=True, exist_ok=True)
    target = state / 'doggytalents'
    if target.is_dir() and tree_digest(target) == PREPARED_SHA256:
        return target
    if offline:
        raise RuntimeError('DTN filtered sources missing or modified; prepare once online')
    if target.exists() or target.is_symlink():
        raise RuntimeError(f'Existing DTN tree differs from pinned build; preserve and move it first: {target}')
    with tempfile.TemporaryDirectory(prefix='dtn-build-', dir=state) as staging:
        source = Path(staging) / 'source'
        source.mkdir()
        checkout(source)
        adapt(source)
        if tree_digest(source) != PREPARED_SHA256:
            raise RuntimeError('DTN prepared tree digest mismatch')
        source.rename(target)
    return target


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('state_dir', type=Path)
    parser.add_argument('--offline', action='store_true')
    args = parser.parse_args()
    print(prepare(args.state_dir, args.offline))
