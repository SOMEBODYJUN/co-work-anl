"""Boundary regressions for the offline evidence/design protocol pilot."""
import copy
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('design_bundle', ROOT / 'minecraft/tools/validate_design_bundle.py')
bundle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bundle)

class ResearchBundle(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((bundle.BASE / 'examples/design-bundle.json').read_text())

    def test_discussion_is_valid_but_not_construction(self):
        result = bundle.check(self.data)
        self.assertEqual(result['specs'], 3)
        self.assertEqual(result['readyBuildTickets'], 0)
        self.assertTrue(result['frozenModelUnchanged'])

    def test_fiction_cannot_supply_historical_fact(self):
        self.data['sources'][2]['kind'] = 'fiction_text'
        with self.assertRaisesRegex(bundle.InvalidBundle, 'Historical claim'):
            bundle.check(self.data)

    def test_fiction_cannot_hide_alongside_historical_evidence(self):
        self.data['sources'][3]['kind'] = 'fiction_text'
        self.data['claims'][2]['units'].append('U.jar')
        with self.assertRaisesRegex(bundle.InvalidBundle, 'Historical claim'):
            bundle.check(self.data)

    def test_changed_source_needs_review(self):
        self.data['sources'][1]['sha256'] = '0' * 64
        with self.assertRaisesRegex(bundle.InvalidBundle, 'source changed'):
            bundle.check(self.data)

    def test_broken_locator_chain_is_rejected(self):
        self.data['claims'][0]['units'] = ['U.never-read']
        with self.assertRaisesRegex(bundle.InvalidBundle, 'Missing units'):
            bundle.check(self.data)

    def test_ready_or_done_is_not_supported(self):
        for status in ['ready', 'done']:
            data = copy.deepcopy(self.data)
            data['buildTickets'][0]['status'] = status
            with self.assertRaisesRegex(bundle.InvalidBundle, 'cannot promote'):
                bundle.check(data)

    def test_unrelated_readme_cannot_claim_playtested(self):
        self.data['specs'][0].update(status='playtested', artifacts=['README.md'], evidence=['README.md'])
        with self.assertRaisesRegex(bundle.InvalidBundle, 'spec status'):
            bundle.check(self.data)

    def test_private_state_is_not_public_source(self):
        self.data['sources'][0]['repositoryPath'] = '.state/private-source.txt'
        with self.assertRaisesRegex(bundle.InvalidBundle, 'private state'):
            bundle.check(self.data)

    def test_conflicted_claim_cannot_pass_blockout_review(self):
        self.data['claims'][0]['status'] = 'conflicted'
        self.data['specs'][0].update(status='reviewed_for_blockout', review={'by':'designer','scope':'paper review'})
        with self.assertRaisesRegex(bundle.InvalidBundle, 'Unreviewed evidence'):
            bundle.check(self.data)

if __name__ == '__main__':
    unittest.main()
