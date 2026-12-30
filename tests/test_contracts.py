import json
from pathlib import Path
import unittest
ROOT=Path(__file__).resolve().parents[1]

class ContractTests(unittest.TestCase):
    def test_workflows_reference_known_sources(self):
        sources={x['id'] for x in json.loads((ROOT/'catalogs/sources.lock.json').read_text(encoding='utf-8'))['sources']}
        for path in (ROOT/'workflows').glob('*.json'):
            item=json.loads(path.read_text(encoding='utf-8'))
            with self.subTest(workflow=path.name):
                self.assertEqual(item['id'],path.stem)
                self.assertTrue(set(item['sources'])<=sources)
                self.assertTrue(item['steps'])
                self.assertEqual(len({s['id'] for s in item['steps']}),len(item['steps']))
                self.assertTrue(all(s['instruction'].strip() for s in item['steps']))
    def test_all_stations_have_cards_and_skills(self):
        stations=json.loads((ROOT/'catalogs/stations.json').read_text(encoding='utf-8'))['stations']
        cards=json.loads((ROOT/'catalogs/capabilities.json').read_text(encoding='utf-8'))['capabilities']
        identifiers={c['id'] for c in cards}
        self.assertTrue({'pp-'+s['id'] for s in stations}<=identifiers)
        for card in cards:
            with self.subTest(card=card['id']):
                self.assertGreaterEqual(len(card['actions']),2)
                body=(ROOT/card['path']).read_text(encoding='utf-8')
                self.assertIn(card['id'],body)
                self.assertIn('---',body)
    def test_recipes_are_explicit_commands(self):
        recipes=json.loads((ROOT/'configs/recipes.json').read_text(encoding='utf-8'))['recipes']
        for recipe in recipes:
            with self.subTest(recipe=recipe['id']):
                for command in recipe['commands']:
                    self.assertIsInstance(command,list)
                    self.assertTrue(command)
                    self.assertNotIn(command[0],['sh','bash','cmd','powershell','pwsh'])
                    self.assertNotIn('--dangerously-skip-permissions',command)

if __name__=='__main__':unittest.main()
