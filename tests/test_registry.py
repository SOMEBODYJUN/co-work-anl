import json
from pathlib import Path
import sys
from pp_test_paths import private_temp
import unittest
from unittest.mock import patch
import contextlib
import io
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import registry

class RegistryTests(unittest.TestCase):
    def setUp(self):
        self.tmp=private_temp();self.addCleanup(self.tmp.cleanup)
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

    def test_matching_user_file_is_not_adopted_and_overwritten(self):
        registry.import_skill(self.path, self.skill())
        own = self.root / "skills/my-learning/SKILL.md"
        dest = self.root / "host" / "my-learning" / "SKILL.md"
        dest.parent.mkdir(parents=True)
        original = own.read_bytes()
        dest.write_bytes(original)
        registry.sync_skills(self.path, "generic", self.root / "host")
        own.write_text("new release", encoding="utf-8")
        report = registry.sync_skills(self.path, "generic", self.root / "host")
        self.assertTrue(report["conflicts"])
        self.assertEqual(dest.read_bytes(), original)

    def test_import_source_links_and_private_files_are_not_followed(self):
        folder = self.skill()
        environment = folder / ".env.local"
        environment.write_text("EXAMPLE=fixture")
        with self.assertRaises(registry.RegistryError):
            registry.import_skill(self.path, folder)
        environment.unlink()
        link = self.root / "alias"
        try:
            link.symlink_to(folder, target_is_directory=True)
        except OSError as exc:
            self.skipTest(str(exc))
        with self.assertRaises(registry.RegistryError):
            registry.import_skill(self.path, link)

    def test_checkout_needs_explicit_registry_to_edit_published_cards(self):
        (self.root / ".git").mkdir()
        args = ["import-skill", str(self.skill())]
        with patch.object(registry, "ROOT", self.root), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(registry.main(args), 2)
            self.assertFalse((self.root / "skills").exists())
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(registry.main(["--registry", str(self.path), *args]), 0)
        card = registry.load_registry(self.path)["capabilities"][0]
        for bad in [{"path": ".local/resources/projects.json"}, {"path": r"\private\file"}, {"type": []}]:
            with self.assertRaises(registry.RegistryError):
                registry.validate_card(dict(card, **bad))

if __name__=='__main__':unittest.main()
