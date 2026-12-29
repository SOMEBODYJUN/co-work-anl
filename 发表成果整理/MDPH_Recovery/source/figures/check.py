"""Compare PDF marks after undoing panel translations and scale changes.

Coordinates are measured in fractions of a panel, with a tolerance for PDF
decimal serialization and MuPDF's single-precision coordinate transforms.
"""
from pathlib import Path

import fitz
import numpy as np

HERE = Path(__file__).resolve().parent
F1_OLD = {'2B4C7E':'boundary', '1E7B4F':'projection', '1F3A60':'profile', 'D97706':'aux'}
F1_NEW = {'194876':'boundary', '00695F':'projection', 'A45A00':'aux'}
F2_OLD = {'788692':'cap2', 'AB6B14':'aa5', 'CB5139':'drs2.5', 'AC2473':'hybrid',
          '7D5BB5':'dpir', '405CA2':'drs1.6', '00796D':'mdph'}
F2_NEW = {'566778':'cap2', '926000':'aa5', 'B44019':'drs2.5', 'A02C6D':'hybrid',
          '7248A0':'dpir', '245A9E':'drs1.6', '00695F':'mdph'}


def plane(page, figure, palette):
    marks = {}
    for d in page.get_drawings():
        r = d['rect']
        if d['type'] == 'f' and 90 < r.width < 140 and 65 < r.height < 100:
            box = r
            row, col = int(r.y0 > 110), int(r.x0 // 150)
            continue
        if not d['color']:
            continue
        key = ''.join(f'{round(v*255):02X}' for v in d['color'])
        if key not in palette:
            continue
        name = palette[key]
        if figure == 2:
            if len(d['items']) < 15 or r.width < 90:
                continue
        else:
            if max(r.width, r.height) < 10:
                continue
            if name == 'projection':
                if len(d['items']) == 1 and d['items'][0][0] == 'c':
                    continue  # non-data direction arrow, distinct from projection segments
                name += ('-arc' if len(d['items']) > 1 else
                         '-y' if r.x0 < (box.x0 + box.x1)/2 and r.width < .01 else '-x')
            if row and name == 'aux' and r.width < .01:
                continue  # vertical guide
            if row and name == 'boundary':
                name = 'profile'
        coords = np.array([tuple(pt) for item in d['items'] for pt in item[1:]])
        k = (row, col, name)
        assert k not in marks, k
        marks[k] = (coords - [box.x0, box.y0]) / [box.width, box.height]
    return marks


def paths(before, after, i):
    a = plane(before, i, F1_OLD if i == 1 else F2_OLD)
    b = plane(after, i, F1_NEW if i == 1 else F2_NEW)
    assert a.keys() == b.keys(), a.keys() ^ b.keys()
    assert len(a) == (17 if i == 1 else 33), list(a)
    if i == 2:
        for p in (before, after):
            dots = [d for d in p.get_drawings() if d['rect'].width > 115 and
                    d['rect'].height == 0 and d['dashes'] and d['dashes'] != '[] 0']
            assert len(dots) == 2
    maximum = 0
    for key in a:
        err = np.max(np.abs(a[key] - b[key]))
        assert err < 2e-6, (key, err)
        maximum = max(maximum, err)
    print(f'Figure {i}: {len(a)} paths checked. Maximum normalized difference {maximum:.3g}.')


def images(before, after):
    left, right = ({img[7]:img[0] for img in p.get_images()} for p in (before, after))
    assert len(left) == 12 and left.keys() == right.keys()
    for name, ix in left.items():
        iy = right[name]
        assert before.parent.xref_stream_raw(ix) == after.parent.xref_stream_raw(iy)
        x, y = fitz.Pixmap(before.parent, ix), fitz.Pixmap(after.parent, iy)
        assert x.digest == y.digest and (x.width, x.height) == (y.width, y.height)
    a, b = (p.get_image_info(hashes=True) for p in (before, after))
    assert [r['digest'] for r in a] == [r['digest'] for r in b]
    for r in b:
        width, xskew, yskew, height, _, _ = r['transform']
        assert xskew == yskew == 0 and width > 0 and height > 0
        assert abs(width/height - r['width']/r['height']) < 1e-5
    print('Figure 3: 12 unchanged image streams and decoded pixel arrays in order.')


def white_contrast(code):
    rgb = np.array(list(bytes.fromhex(code))) / 255
    linear = np.where(rgb < .04045, rgb/12.92, ((rgb+.055)/1.055)**2.4)
    return 1.05 / (.05 + linear @ [.2126, .7152, .0722])


def main():
    for i in (1, 2, 3):
        path = HERE / f'figure{i}.pdf'
        with fitz.open(HERE / 'original' / path.name) as orig, fitz.open(path) as new:
            before, after = orig[0], new[0]
            assert max(abs(a-b) for a, b in zip(before.rect, after.rect)) < .0001
            assert all(new.extract_font(f[0])[3] for f in after.get_fonts())
            if i < 3:
                assert not after.get_images()
                paths(before, after, i)
            else:
                images(before, after)
    inks = set(F1_NEW) | set(F2_NEW) | {'162D46', '42596B'}
    score = min(map(white_contrast, inks))
    print(f'Minimum main-ink contrast against white: {score:.2f} to 1.')
    assert score >= 4.5


if __name__ == '__main__':
    main()
