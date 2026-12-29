"""Re-extract the locked paper's figure forms and plot inputs from this repository.

This provenance step is optional. Only draw.py and its local assets are needed
to redraw. Re-run recover_assets.py if auditing against the original records.
"""
import csv
import hashlib
import json
from pathlib import Path
import re

from pypdf import PdfReader, PdfWriter
from pypdf.generic import ContentStream, DecodedStreamObject, DictionaryObject, NameObject

HERE = Path(__file__).resolve().parent
PDF = HERE / "../../reference/original.pdf"
PNP = HERE / "../../../../research/code/mdph-pnp"
DIGEST = "f98d469cf4c8ebf61df56d7aee5f30c047978fae441b5f357bf569b407cc1298"


def point_stream(obj, raw):
    s = DecodedStreamObject()
    s.set_data(raw)
    obj[NameObject("/Contents")] = obj.indirect_reference.pdf._add_object(s)


def crop(number, forms, ops):
    """Place just the original figure XObjects. Keep the literal BBoxes and masks."""
    writer = PdfWriter()
    w, h = map(float, forms[0]["/BBox"][2:])
    scale = {1: 0.60414, 2: 0.51324, 3: 0.5004}[number]
    gap = 150.924 if number == 2 else 0  # vertical baseline separation in PDF bp
    page = writer.add_blank_page(width=w * scale, height=h * scale + gap)
    res = DictionaryObject()
    page["/Resources"][NameObject("/XObject")] = res
    for i, form in enumerate(forms):
        res[NameObject(f"/Panel{i}")] = form.indirect_reference.clone(writer)
    stream = b"".join(f"q {scale} 0 0 {scale} 0 {offset} cm /Panel{i} Do Q\n".encode()
                      for i, offset in enumerate(ops))
    point_stream(page, stream)
    writer.write(HERE / "original" / f"figure{number}.pdf")


def geometry(form, reader):
    """Extract actual drawn paths, not a fitted curve or a pixel approximation."""
    paths, current = [], []
    for args, cmd in ContentStream(form, reader).operations:
        if cmd in (b'm', b'l', b'c', b're'):
            current.append(list(map(float, args)))
        if cmd in (b'S', b'B', b'f', b'n') and current:
            paths.append(current)
            current = []
    assert len(paths) == 155
    # Absolute starting transformation, then a relative one, for each marker pair.
    pattern = rb'1 0 0 1 ([-\d.]+) ([-\d.]+) cm /M([012]) Do'
    offsets = re.findall(pattern, form.get_data())
    assert [k for _, _, k in offsets] == [b'0', b'0', b'1', b'1', b'2', b'2']
    panels = []
    for i, row in enumerate((
        (1, 3, 9, 20, 13, 15, 83, 95, 97),
        (29, 31, 31, 43, 39, 41, 106, 119, 121),
        (54, 56, 64, 72, 68, 70, 129, 141, 143),
    )):
        fields = ('frame', 'set', 'boundary', 'ray', 'y_py', 'x_px',
                  'plot', 'profile', 'secondary')
        panel = {name: paths[k] for name, k in zip(fields, row)}
        x, y, _ = offsets[2*i]
        u, v, _ = offsets[2*i+1]
        panel["marks"] = [[float(x), float(y)], [float(x)+float(u), float(y)+float(v)]]
        panels.append(panel)
    panels[0]["projection_arrow"] = paths[16]
    panels[1]["projection_arc"] = paths[45]
    panels[2]["switch_guide"] = paths[58]
    panels[2]["switch"] = [paths[154][0][0], paths[154][1][1]]
    (HERE / 'data/geometry.json').write_text(json.dumps(panels, indent=2) + '\n')


def trajectories():
    methods = {'cap2', 'aa5', 'drs2.5', 'hybrid', 'dpir', 'drs1.6', 'mdph'}
    fields = ['tag', 'index', 'prior', 'method', 'nfe', 'alpha', 'residual', 'psnr']
    points, found = [], set()
    # Identical selection and file order to benchmarks/figures.py:plot_runs.
    for tag in ['motion10', 'brain4', 'paired4', 'ab4']:
        for line in (PNP / 'results/runs' / tag / 'raw.jsonl').read_text().splitlines():
            r = json.loads(line)
            if r['index'] != 2 or r['method'] not in methods:
                continue
            assert r['prior'] == 'ffdnet' and r['status'] == 'budget'
            assert r['tag'] == tag and len(r['history']) == r['nfe']
            found.add((tag == 'motion10', r['method']))
            for k, s in enumerate(r['history'], 1):
                assert s['nfe'] == k and not s['rejected']
                points.append([r[name] for name in fields[:4]] + [s[name] for name in fields[4:]])
    assert len(found) == 13 and len(points) == 7*50 + 6*16
    with (HERE / 'data/trajectories.csv').open('w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(fields)
        w.writerows(points)


def main():
    assert hashlib.sha256(PDF.read_bytes()).hexdigest() == DIGEST
    reader = PdfReader(PDF)
    figures = [reader.pages[i]["/Resources"]["/XObject"][f"/Im{j}"]
               for j, i in enumerate([8, 31, 31, 31], 1)]
    for form, name in zip(figures[1:], ['motion10-trace', 'brain4-trace', 'brain4']):
        native = PdfReader(PNP / 'figures' / f'{name}.pdf').pages[0]
        raw = native.get_contents().get_data()
        if name.endswith('trace'):
            # A white rectangle on each embedded plot obscures the case header.
            assert form.get_data() == b'q\n' + raw + b'\nQ\nq\n1 1 1 rg\n0 234.47175 370 46 re\nf\nQ\n'
        else:
            assert form.get_data() == raw
            for key, im in native['/Resources']['/XObject'].items():
                stored = form['/Resources']['/XObject'][key]
                assert stored.get_data() == im.get_object().get_data()
    (HERE / 'original').mkdir(exist_ok=True)
    (HERE / 'data').mkdir(exist_ok=True)
    crop(1, figures[:1], [0])
    crop(2, figures[1:3], [150.924, 0])
    crop(3, figures[3:], [0])
    geometry(figures[0], reader)
    trajectories()


if __name__ == '__main__':
    main()
