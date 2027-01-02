"""Bake the 128 px cuboid atlas used by ReedBeastRenderer. No source images or downloads."""
from pathlib import Path
from PIL import Image


OUTPUT = Path(__file__).resolve().parents[1] / (
    "mod/src/main/resources/assets/pineapple_workstation/textures/entity/reed_beast.png"
)
# Shaded black lacquer, vermilion and gilt, with antler tips left bare.
PALETTE = {
    "k": "221920", "d": "39222a", "w": "53302c", "b": "774338", "r": "9f382b",
    "s": "d24d2e", "t": "ff8544", "g": "d79b53", "a": "9b6940", "i": "ead0a0",
    "h": "fff1c7", "l": "c3a374", "m": "607b72", "v": "afbb91",
}


def atlas():
    image = Image.new("RGBA", (128, 128))
    painted = set()

    def dot(x, y, key):
        if (x, y) in painted:
            raise ValueError(f"Overlapping UV at {x},{y}")
        painted.add((x, y))
        shade = ((x * 17 + y * 29 + x * y * 3) % 13) - 6
        rgb = bytes.fromhex(PALETTE[key])
        image.putpixel((x, y), tuple(min(255, value + shade) for value in rgb) + (255,))

    def box(u, v, width, height, depth, cap, sides):
        # Minecraft unfurls the four walls into one strip below the two end faces.
        assert len(sides) == height
        for i in range(2 * width):
            for j in range(depth):
                inset = min(i % width, width - 1 - i % width, j, depth - j - 1)
                dot(u + depth + i, v + j, cap[min(inset, len(cap) - 1)])
        cursor = u
        for length in (depth, width, depth, width):
            for y, row in enumerate(sides):
                for x in range(length):
                    dot(cursor + x, v + depth + y, row[x % len(row)])
            cursor += length

    # The bands alternate a running cloud, a bright thread and a notched gilt edge.
    box(0, 0, 20, 3, 20, "brd", ["rbwbr", "wwdwd", "kdkdk"])
    box(0, 44, 18, 1, 18, "ag", ["ggag"])
    box(0, 24, 16, 3, 16, "rsd", ["grrr", "srwrsrrr", "dwdd"])
    box(68, 24, 12, 5, 12, "bdw", ["dddd", "gwddwg", "rrsrrg", "gsrrsg", "drwd"])
    box(0, 64, 22, 4, 8, "rwdd", [
        "sgssrr", "ddkddr", "agdbba", "rrwrrw",
    ])
    box(80, 0, 6, 14, 6, "wad", [
        "rddrrs", "bgwrrb", "rwwwsr", "gsgdrs", "sgkgrr", "ggksrr", "rgswrr",
        "rrwsgs", "rrskgg", "rrgkgs", "srdgsg", "rswwwr", "brrwgb", "srrddr",
    ])
    box(104, 0, 4, 6, 4, "bg", ["rgsr", "srrs", "aggg", "ggia", "gamg", "bgag"])

    # The repeated hooked lines wrap from the cheek around to the back of the head.
    box(72, 44, 12, 10, 10, "rdwwr", [
        "wrwwww", "dggdddrddd", "gssgddsgrd", "sgksggrsgd", "rggsgdkgsd",
        "drsgrdrgsr", "rdsggggsrd", "rdrssrrddr", "brsrbb", "dwwd",
    ])
    box(64, 64, 9, 4, 6, "rwdb", ["wrsrdrsrw", "srrdsdrrs", "ggsrrrsgg", "rssstsssr"])
    box(0, 78, 9, 2, 10, "rdd", ["ssggsggss", "rdwwrwwdr"])
    box(40, 78, 11, 2, 3, "bs", ["rrssrg", "gisrsigg"])
    box(96, 65, 3, 5, 2, "g", ["srs", "sgs", "rgr", "srs", "bwb"])
    box(108, 65, 4, 4, 2, "r", ["brgr", "gkkg", "rkkg", "brsr"])
    box(40, 92, 3, 3, 1, "g", ["hit", "hkt", "tgs"])
    box(68, 92, 3, 2, 2, "d", ["bkw", "dkk"])
    box(68, 76, 4, 1, 7, "str", ["srss"])
    box(80, 92, 4, 1, 3, "rst", ["rrsr"])
    box(50, 92, 1, 2, 1, "h", ["i", "h"])

    # A weathered fitting and a gradation from browned roots to pale, polished points.
    box(54, 92, 3, 3, 3, "am", ["mgm", "gvg", "mam"])
    box(96, 92, 4, 2, 4, "ga", ["mvgm", "agag"])
    box(0, 92, 3, 8, 3, "l", ["iil", "lil", "lil", "lil", "lil", "all", "aal", "aba"])
    box(14, 92, 2, 7, 2, "i", ["hi", "ii", "ii", "il", "il", "li", "li"])
    box(24, 92, 2, 5, 2, "i", ["hi", "hi", "ii", "ii", "il"])
    box(35, 92, 1, 4, 1, "h", ["h", "h", "i", "i"])
    return image


if __name__ == "__main__":
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    atlas().save(OUTPUT)
