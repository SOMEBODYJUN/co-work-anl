"""Failures here concern installed assets only. Test timing, rendering and sound separately in game."""
from pathlib import Path
import json
import unittest
from PIL import Image

RES = Path(__file__).resolve().parents[1]/'mod/src/main/resources/assets/pineapple_workstation'
NS = 'pineapple_workstation:'


def read(key):
    return json.loads((RES/(key+'.json')).read_text())


class ReedAssets(unittest.TestCase):
    def test_linked_model_files_and_box_bounds(self):
        variants=read('blockstates/reed_desk')['variants']
        self.assertEqual(set(variants),{f'form={i}' for i in range(9)})
        models=[item['model'] for item in variants.values()]
        for trim in ['border','eye','sun']:
            models.append(read('blockstates/reed_'+trim)['variants']['']['model'])
        models+= [NS+'item/reed_cup', NS+'item/reed_print']
        for key in models:
            model=read('models/'+key.removeprefix(NS))
            for texture in model['textures'].values():
                path=RES/'textures'/(texture.removeprefix(NS)+'.png')
                with Image.open(path) as file:
                    self.assertEqual(file.size,(16,16))
                    file.verify()
            for box in model.get('elements',[]):
                self.assertTrue(all(0<=a<b<=16 for a,b in zip(box['from'],box['to'])))
                for face in box['faces'].values():
                    self.assertIn(face['texture'][1:],model['textures'])
        with Image.open(RES/'textures/entity/reed_beast.png') as beast:
            self.assertEqual(beast.size,(128,128))
            beast.verify()

    def test_spatial_sounds_and_subtitles(self):
        sounds=read('sounds')
        for event in ('wake','strike','rest','dog','hollow','line','clink','answer'):
            sound=sounds['reed.'+event]
            for code in ('en_us','zh_cn'):
                self.assertIn(sound['subtitle'],read('lang/'+code))
            for item in sound['sounds']:
                p=RES/'sounds'/(item['name'].removeprefix(NS)+'.ogg')
                data=p.read_bytes()
                self.assertEqual(data[:4],b'OggS')
                packet=data.index(b'\x01vorbis')
                self.assertEqual(data[packet+11],1)
                self.assertEqual(int.from_bytes(data[packet+12:packet+16],'little'),32000)
