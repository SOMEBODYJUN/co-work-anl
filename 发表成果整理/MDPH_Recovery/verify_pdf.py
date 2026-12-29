#!/usr/bin/env python3
"""Compare the manuscript text in the two pdfLaTeX builds with the supplied PDF.

Run with Python 3.9+ and PyMuPDF. No rendering, OCR, or external diff command is
required. The default comparison keeps punctuation, ligatures, line-end hyphens,
and TeX font character codes. Exit status 0 means the selected text test passed,
1 means a text mismatch, and 2 means the test could not run.
"""
import argparse
import collections
import difflib
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import NamedTuple

try:
    import pymupdf as fitz
except ImportError:
    import fitz

BASE = Path(__file__).resolve().parent
DEFAULT_PDFS = [BASE / "output" / name for name in (
    "metric_distance_profile.pdf", "metric_distance_profile_original_figures.pdf")]
IMAGE = re.compile(rb"/(Im[0-9]+)\s+Do\b")
FLAGS = (fitz.TEXT_USE_CID_FOR_UNKNOWN_UNICODE | fitz.TEXT_INHIBIT_SPACES
         | fitz.TEXT_PRESERVE_LIGATURES)


class Glyph(NamedTuple):
    char: str
    font: str
    size: float
    page: int
    x: float
    y: float
    width: float


def digest(data):
    return hashlib.sha256(data).hexdigest()


def extract(path):
    """Omit external figures only in memory. Retain every caption and table."""
    data = path.read_bytes()
    glyphs, figures, footers = [], [], []
    with fitz.open(stream=data, filetype="pdf") as doc:
        for page in doc:
            num = page.number + 1
            width, height = page.rect.width, page.rect.height
            for xref in page.get_contents():
                content = doc.xref_stream(xref)
                names = IMAGE.findall(content)
                if names:
                    figures.append({"page": num, "objects": [n.decode() for n in names]})
                    doc.update_stream(xref, IMAGE.sub(b"", content))
            for block in page.get_text("rawdict", flags=FLAGS, sort=False)["blocks"]:
                for line in block.get("lines", []):
                    spans = line["spans"]
                    code = "".join(ch["c"] for sp in spans for ch in sp["chars"])
                    x0, y0, x1, _ = line["bbox"]
                    # The supplied manuscript has a single centered page number.
                    if (code == str(num) and y0 > height - 60
                            and abs((x0 + x1 - width) / 2) < 5):
                        footers.append(num)
                        continue
                    for sp in spans:
                        for ch in sp["chars"]:
                            # A math font can use a whitespace code for a visible
                            # delimiter. Do not apply str.strip() or isspace().
                            x, y = ch["origin"]
                            glyphs.append(Glyph(ch["c"], sp["font"], round(sp["size"], 4),
                                                num, round(x, 4), round(y, 4), width))
        page_count = len(doc)
    if not glyphs:
        raise ValueError(f"No manuscript glyphs extracted from {path.name}")
    text = "".join(g.char for g in glyphs)
    info = {
        "file": path.name, "sha256": digest(data), "pages": page_count,
        "excluded_figures": figures, "excluded_footers": footers,
        "glyphs": len(text), "ordered_text_sha256": digest(text.encode("utf-8")),
    }
    return text, glyphs, info


def alignment(a, b):
    """Yield matching and differing spans, using long exact runs as anchors.

    Matching overlapping 16-character slices avoids quadratic work on repeated
    single letters in a long article. Compare the gaps at character resolution.
    """
    if a == b:
        yield "equal", 0, len(a), 0, len(b)
        return
    n = 16
    def chunks(s):
        return [s[i:i+n] for i in range(len(s)-n+1)]

    u = v = 0
    matcher = difflib.SequenceMatcher(None, chunks(a), chunks(b), autojunk=False)
    for i, k, length in matcher.get_matching_blocks():
        if not length:
            i, k = len(a), len(b)
        elif i < u or k < v:
            continue
        part = difflib.SequenceMatcher(None, a[u:i], b[v:k],
                                       autojunk=max(i-u, k-v) > 2000)
        for tag, j, m, l, r in part.get_opcodes():
            yield tag, u+j, u+m, v+l, v+r
        if length:
            u, v = i+length+n-1, k+length+n-1
            yield "equal", i, u, k, v


def possible_wrap(glyphs, i):
    """Restrict optional exceptions to word breaks at the manuscript margin."""
    if not 0 < i < len(glyphs) - 1:
        return False
    prev, dash, nxt = glyphs[i-1:i+2]
    return (dash.char == "-" and prev.char.isalpha() and nxt.char.isalpha()
            and "Roman" in dash.font and dash.page == prev.page
            and abs(dash.y-prev.y) < 1 and dash.x > 0.85*dash.width
            and nxt.x < 0.43*nxt.width
            and (nxt.page == dash.page+1 or
                 (nxt.page == dash.page and nxt.y > dash.y+4)))


def where(glyphs, i):
    if i >= len(glyphs):
        return {"index": i, "end": True}
    g = glyphs[i]
    return {"index": i, "page": g.page, "x": g.x, "y": g.y}


def compare(ref, target, strip):
    a, left, _ = ref
    b, right, info = extract(target)
    differences, wraps = [], []
    stats = collections.defaultdict(collections.Counter)
    styles = collections.Counter()
    for tag, i, j, k, l in alignment(a, b):
        if tag != "equal":
            difference = {
                "type": tag, "reference": where(left, i), "target": where(right, k),
                "before": a[max(i-26, 0):i], "original": a[i:j], "recovered": b[k:l],
                "after": a[j:j+26],
            }
            if strip and ((j == i+1 and l == k and possible_wrap(left, i))
                          or (l == k+1 and j == i and possible_wrap(right, k))):
                wraps.append(difference)
            else:
                differences.append(difference)
            continue
        if a[i:j] != b[k:l]:
            raise ValueError("Inconsistent text alignment")
        for p, q in zip(left[i:j], right[k:l]):
            row = stats[p.page]
            row["aligned"] += 1
            row["page_changed"] += int(p.page != q.page)
            row["font_changed"] += int(p.font != q.font)
            row["size_changed"] += int(p.size != q.size)
            if p.font != q.font or p.size != q.size:
                styles[p.page, p.font, p.size, q.font, q.size] += 1
            dx, dy = abs(p.x-q.x), abs(p.y-q.y)
            row["origin_changed"] += int(dx > 0 or dy > 0)
            row["max_abs_dx"] = max(row["max_abs_dx"], round(dx, 4))
            row["max_abs_dy"] = max(row["max_abs_dy"], round(dy, 4))
    aligned = sum(row["aligned"] for row in stats.values())
    if (aligned + sum(len(d["original"]) for d in differences + wraps) != len(a)
            or aligned + sum(len(d["recovered"]) for d in differences + wraps) != len(b)):
        raise ValueError("Incomplete text alignment")
    return {
        "target": info, "strict_ordered_text_equal": a == b,
        "selected_text_test_passed": not differences and (strip or a == b),
        "text_differences": differences, "ignored_possible_wraps": wraps,
        "aligned_glyphs": aligned,
        "style_changes": [
            {"page": p, "reference": [f, s], "target": [g, t], "count": count}
            for (p, f, s, g, t), count in sorted(styles.items())],
        "aligned_glyphs_by_reference_page": dict(sorted(stats.items())),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", type=Path, default=BASE / "reference" / "original.pdf")
    parser.add_argument("pdfs", type=Path, nargs="*", help="Target PDF files (default both builds)")
    parser.add_argument("--strip", action="store_true",
                        help="Allow and list isolated word-end hyphens at a line wrap")
    parser.add_argument("--output", type=Path, help="Write JSON here instead of standard output")
    args = parser.parse_args()
    targets = args.pdfs or DEFAULT_PDFS
    if args.output and args.output.resolve() in {p.resolve() for p in [args.reference, *targets]}:
        parser.error("The JSON report path must differ from every input PDF.")
    ref = extract(args.reference)
    comparisons = [compare(ref, pdf, args.strip) for pdf in targets]
    passed = all(result["selected_text_test_passed"] for result in comparisons)
    report = {
        "pymupdf": fitz.VersionBind,
        "comparison": "ordered text with listed wrap exceptions" if args.strip else "strict ordered text",
        "scope": ("Captions and tables included. /Im<number> Do figure objects and centered "
                  "page numbers excluded. No inferred spaces. Ligatures, punctuation and unmapped "
                  "TeX character codes preserved. Font/size and page/origin differences reported "
                  "on aligned text only, with coordinates and sizes in PDF points rounded to "
                  "four decimals. Locations use zero-based glyph indices and one-based pages. "
                  "Typography does not control exit status. Vector rules, links, and image "
                  "contents are outside this text comparison."),
        "reference": ref[2], "comparisons": comparisons, "passed": passed,
    }
    payload = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload, encoding="utf-8")
    else:
        sys.stdout.write(payload)
    return 0 if passed else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"PDF verification failed: {exc}", file=sys.stderr)
        sys.exit(2)
