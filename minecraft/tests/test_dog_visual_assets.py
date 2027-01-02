"""Offline checks on the actual resource files. No client or copied textures required."""
import json
import math
from pathlib import Path
import unittest


RESOURCES = Path(__file__).resolve().parents[1] / "mod/src/main/resources"
NS = "pineapple_workstation"
ASSETS = RESOURCES / "assets" / NS


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def parts(nodes):
    for node in nodes:
        yield node
        yield from parts(node.get("children", []))


class DogVisualAssets(unittest.TestCase):
    def setUp(self):
        skin, = read(ASSETS / "textures/entity/dog/skin.json")["dog_skins"]
        self.assertEqual(skin["skin_id"], "doggytalents:textures/entity/dog/classical/wolf_spotted")
        namespace, model_id = skin["use_model"].split(":")
        self.assertEqual(namespace, NS)
        self.model = read(ASSETS / "doggytalents/dog_models" / (model_id + ".json"))
        self.bones = {p["id"]: p for p in parts(self.model["parts"])}

    def test_rig_and_standing_contacts(self):
        expected = {"head", "body", "upper_body", "tail"}
        legs = {f"{side}_{end}_leg" for side in ("left", "right") for end in ("front", "hind")}
        self.assertTrue(expected | legs <= {p["id"] for p in self.model["parts"]})
        for parent, child in (("head", "real_head"), ("tail", "real_tail"),
                              ("real_head", "left_ear"), ("real_head", "right_ear")):
            self.assertIn(child, [p["id"] for p in self.bones[parent]["children"]])
        for leg in legs:
            self.assertAlmostEqual(min(c["from"][1] for c in self.bones[leg]["cubes"]), 0)
        # FORTE multiplies both the stock 0.6 x 0.85 box and the model by 1.3.
        # Bound the neutral head before ear rotation. Baked positions are checked in game.
        scale = self.model["props"]["scale"] / 16
        top = max(c["to"][1] for c in self.bones["real_head"]["cubes"]) * scale
        self.assertTrue(0.78 <= top <= 0.85 * 1.08)
        for ear in ("right_ear", "left_ear"):
            extent = max(abs(c[key][0]) for c in self.bones[ear]["cubes"] for key in ("from", "to"))
            self.assertLess(extent * scale, 0.3 * 1.08)

    def test_box_uv_regions(self):
        # Each cuboid samples a single opaque swatch of the 64 x 32 DTN texture.
        width, height = self.model["texture_size"]
        texel_w, texel_h = width / 64, height / 32
        for bone in self.bones.values():
            for box in bone.get("cubes", []):
                dx, dy, dz = (b - a for a, b in zip(box["from"], box["to"], strict=True))
                self.assertTrue(all(math.isfinite(d) and d > 0 for d in (dx, dy, dz)), box)
                u, v = box["uv"]
                self.assertTrue(0 <= u < width and 0 <= v < height, box)
                self.assertLess(u % texel_w + 2 * (dx + dz), texel_w, box)
                self.assertLess(v % texel_h + dy + dz, texel_h, box)

    def test_coat_is_not_a_mirror(self):
        def patches(bone, side):
            # Ignore the centre and compare the outer markings after mirroring back.
            return {(tuple(c["uv"]), *c["from"][1:], *c["to"][1:])
                    for c in self.bones[bone]["cubes"]
                    if c["from"][0] * side > 0 and c["to"][0] * side > 0}

        for right, left in (("right_ear", "left_ear"), ("body", "body"), ("upper_body", "upper_body")):
            a, b = patches(right, 1), patches(left, -1)
            self.assertTrue(a and b)
            self.assertNotEqual(a, b)

    def test_kennel_recipe_and_item(self):
        recipe = read(RESOURCES / "data" / NS / "recipe/dog_house_kit.json")
        ingredients = {recipe["key"][key]["item"] for row in recipe["pattern"] for key in row if key != " "}
        self.assertTrue({"doggytalents:food_bowl", "doggytalents:dog_bed"} <= ingredients)
        namespace, item = recipe["result"]["id"].split(":")
        self.assertEqual((namespace, item), (NS, "dog_house_kit"))
        model = read(ASSETS / "models/item" / (item + ".json"))
        for element in model["elements"]:
            for face in element["faces"].values():
                self.assertIn(face["texture"].removeprefix("#"), model["textures"])
        for language in ("zh_cn", "en_us"):
            self.assertTrue(read(ASSETS / "lang" / (language + ".json"))[f"item.{namespace}.{item}"])
