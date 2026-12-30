import json
from pathlib import Path
import sys
import tempfile
import unittest
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import registry

class RegistryTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name);self.path=self.root/'catalogs/capabilities.json'
        registry.atomic_json(self.path,{'schema_version':1,'capabilities':[]})
    def skill(self,name='my-learning'):
        source=self.root/'input'/name;source.mkdir(parents=True)
        (source/'SKILL.md').write_text('---\nname: '+name+'\ndescription: 我自己的学习方法\n---\n# 原始学习方法\n原意不改。',encoding='utf-8')
        return source
    def test_import_and_search_and_repeated_import(self):
        source=self.skill();registry.import_skill(self.path,source)
        result=registry.search_cards(registry.load_registry(self.path),'学习')
        self.assertEqual(result[0]['id'],'my-learning')
        self.assertEqual((source/'SKILL.md').read_bytes(),(self.root/'skills/my-learning/SKILL.md').read_bytes())
        with self.assertRaises(registry.RegistryError):registry.import_skill(self.path,source)
    def test_sync_preserves_local_edits(self):
        registry.import_skill(self.path,self.skill());dest=self.root/'host skills'
        first=registry.sync_skills(self.path,'hermes',dest)
        self.assertEqual(first['conflicts'],[])
        edited=dest/'my-learning/SKILL.md';edited.write_text('个人修改',encoding='utf-8')
        result=registry.sync_skills(self.path,'hermes',dest)
        self.assertTrue(result['conflicts']);self.assertEqual(edited.read_text(encoding='utf-8'),'个人修改')
    def test_import_refuses_credentials(self):
        source=self.skill();(source/'.env').write_text('EXAMPLE=private')
        with self.assertRaises(registry.RegistryError):registry.import_skill(self.path,source)
        self.assertEqual(registry.load_registry(self.path)['capabilities'],[])
    def test_rejects_traversal_and_duplicate(self):
        registry.import_skill(self.path,self.skill());card=registry.load_registry(self.path)['capabilities'][0]
        card['path']='../private.txt'
        with self.assertRaises(registry.RegistryError):registry.register(self.path,card,True)
        card['path']='skills/my-learning/SKILL.md'
        with self.assertRaises(registry.RegistryError):registry.register(self.path,card)
    def test_bad_type_and_null_fields(self):
        with self.assertRaises(registry.RegistryError):registry.validate_card({'id':None})
        with self.assertRaises(registry.RegistryError):registry.validate_card([])

if __name__=='__main__':unittest.main()
