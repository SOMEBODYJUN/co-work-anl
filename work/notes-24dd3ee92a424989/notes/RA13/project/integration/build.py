"""Assemble the actual RA13 observations into drafts and the repository ledger."""
import argparse
import hashlib
import json
from pathlib import Path


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def sha(value):
    return hashlib.sha256(value).hexdigest()


def sha_file(path):
    return sha(path.read_bytes())


def overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


class Manuscript:
    def __init__(self, artifact_id, path, targets):
        self.artifact_id = artifact_id
        self.path = path
        self.targets = targets
        self.lines = []

    def add(self, identifier, text, *, origin="editorial", sources=(), kind="", layout=None):
        lines = text.strip().splitlines()
        if not lines:
            raise ValueError(f"Empty text for {identifier}")
        start = len(self.lines) + 1
        self.lines.extend(lines)
        references = list(dict.fromkeys(evidence for source in sources for evidence in source["evidence_ids"]))
        evidence_ids = references or ["artifact:editorial"]
        explanation = ""
        if layout:
            evidence_ids = layout["evidence_ids"]
            explanation = layout["explanation"]
        elif origin == "editorial":
            explanation = "编排标题、范围或物理页定位。"
        elif origin == "supplement":
            explanation = f"编者新增{kind}，与当前原稿内容并列以便复习。"
        self.targets.append({
            "id": identifier, "artifact_id": self.artifact_id,
            "start_line": start, "end_line": len(self.lines),
            "text_sha256": sha("\n".join(lines).encode()),
            "source_ids": [source["id"] for source in sources],
            "status": "unresolved" if any(source["status"] == "unresolved" for source in sources) else "resolved",
            "origin": origin, "old_ids": [],
            "evidence_ids": evidence_ids,
            "explanation": explanation,
        })
        self.lines.append("")

    def save(self):
        self.path.write_text("\n".join(self.lines).rstrip() + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    args = parser.parse_args()
    project = args.project
    author_path = project / "proposals/author"
    merged_path = project / "integration/pages"
    second_path = project / "reviews/visual-second"
    manifest = read(project / "manifest.json")
    supplements = read(Path(__file__).with_name("supplements.json"))
    read_pages = {}
    for layout in manifest["pages"]:
        page = layout["id"]
        first_file = author_path / f"{page}.json"
        revised_file = merged_path / f"{page}.json"
        if first_file.exists():
            read_pages[page] = (layout, read(first_file), read(revised_file if revised_file.exists() else first_file))
    if not read_pages:
        raise ValueError("No authored pages")
    targets, sources, checks, region_checks, issues, recoveries = [], [], [], [], [], []
    scan = {}
    for page, (layout, first, actual) in read_pages.items():
        page_number = layout["number"]
        scan[page] = []
        for index, unit in enumerate(actual["units"], 1):
            if unit["label"] in {"空白物理页", "题后无解答"}:
                continue
            source_id = f"RA13-P{page_number:03d}-U{index:03d}"
            bbox = unit["bbox"]
            if not (0 <= bbox[0] < bbox[2] <= layout["width_px"] and 0 <= bbox[1] < bbox[3] <= layout["height_px"]):
                raise ValueError(f"{source_id}: invalid pixel bounds {bbox}")
            regions = [item["id"] for item in layout["regions"] if overlap(bbox, item["bbox_px"])]
            status = "unresolved" if unit["status"] == "unresolved" else "resolved"
            item = {
                "id": source_id, "page_id": page, "region_ids": regions, "bbox_px": bbox,
                "label": f'{unit["kind"]}｜{unit.get("label_override", unit["label"])}', "status": status,
                "transcription_target_ids": [f"T-{source_id}"], "study_target_ids": [f"S-{source_id}"],
                "evidence_ids": [f"image:{value}" for value in [page] + regions],
            }
            if "crop_id" in unit:
                item["evidence_ids"].append(f'artifact:{unit["crop_id"]}')
            if status == "unresolved":
                issues.append({
                    "id": f"unresolved-{source_id}", "status": "open",
                    "description": f'{page} 原稿待恢复：{unit["label"]}',
                    "related_ids": [source_id], "evidence_ids": item["evidence_ids"],
                    "resolution": "",
                })
            sources.append(item)
            scan[page].append((unit, item))

        second = second_path / f"{page}.json"
        observations = [(1, "/root/ra13_author", first)]
        if second.exists() and (second_path / "comparison.complete.json").exists():
            observations.append((2, "/root/ra13_second", read(second)))
        page_units = [s for _, s in scan[page]]
        for number, identity, visual in observations:
            regions = [item["id"] for item in layout["regions"]]
            if set(visual["regions"]) != set(regions):
                raise ValueError(f"Missing observed regions in {page} pass {number}")
            page_assessment = "content" if page_units else "blank"
            if any(s["status"] == "unresolved" for s in page_units):
                page_assessment = "unresolved"
            common = {"pass": number, "reviewer_id": identity, "session_id": identity}
            checks.append({
                **common, "id": f"page-{number}-{page}", "page_id": page,
                "assessment": page_assessment, "source_unit_ids": [s["id"] for s in page_units],
                "cross_region_unit_ids": [s["id"] for s in page_units if len(s["region_ids"]) > 1],
                "evidence_ids": [f"image:{page}"] + [f"image:{rid}" for rid in regions],
                "observation": visual["layout"] + " " + " ".join(visual["regions"].values()),
                "layout_observation": visual["layout"],
            })
            for region in regions:
                units = [s for s in page_units if region in s["region_ids"]]
                assessment = "content" if units else "blank"
                if any(s["status"] == "unresolved" for s in units):
                    assessment = "unresolved"
                region_checks.append({
                    **common, "id": f"region-{number}-{region}", "region_id": region,
                    "assessment": assessment, "source_unit_ids": [s["id"] for s in units],
                    "evidence_ids": [f"image:{page}", f"image:{region}"],
                    "observation": visual["regions"][region],
                })

    editorial = project / "editorial-scope.md"
    editorial.write_text(
        "# RA13 编排与核验范围\n\n"
        "本次提供的原稿；未提供对应旧稿。保真转写使用物理页序。"
        "复习稿保留原稿片段，另用蓝色提示标明补证、解答和订正。"
        "标题、目录与页码定位均为编辑编排。第 13 页普通空白作来源记录。\n\n"
        "第 12 页问题下方留白对应正文目标 `T-p0012-layout`、`S-p0012-layout`，关联本页两遍全页记录与中下四区的空白观察。\n"
        "第 13 页物理空白对应正文目标 `T-p0013-layout`、`S-p0013-layout`，关联本页两遍全页及六区的空白观察。\n",
        encoding="utf-8",
    )
    def blank_layout(page_id, region_ids):
        page_records = [check["id"] for check in checks if check["page_id"] == page_id]
        region_records = [check["id"] for check in region_checks
                          if check["region_id"] in region_ids and check["assessment"] == "blank"]
        return {
            "explanation": "留白的来源记录：" + "、".join(page_records + region_records) + "。",
            "evidence_ids": ["image:" + identifier for identifier in [page_id, *region_ids]],
        }

    empty_layouts = {
        "p0012": blank_layout("p0012", [f"p0012-r{row}c{col}" for row in (2, 3) for col in (1, 2)]),
        "p0013": blank_layout("p0013", [f"p0013-r{row}c{col}" for row in (1, 2, 3) for col in (1, 2)]),
    }
    source = Manuscript("transcription", project / "source-transcript.md", targets)
    study = Manuscript("study", project / "study-notes.md", targets)
    source.add("T-title", "# 实分析第 13 讲 · 保真转写\n\n"
               "按 13 页 PDF 的物理页序保留原稿，页码由编辑补入。〔识读编号〕指向来源记录。")
    study.add("S-title", "# 实分析第 13 讲 · Lebesgue 积分\n\n"
              "正文保留原稿。蓝色提示标示编者补证、例题解答和订正。"
              "红色标示原稿有明确预留的待填内容。")
    headings = [
        ("simple", "一、非负简单函数的积分", ["p0001", "p0002"]),
        ("definition", "二、非负可测函数积分的上确界定义", ["p0003", "p0004"]),
        ("properties", "三、积分性质、Markov 不等式和完备测度", ["p0004", "p0005"]),
        ("convergence", "四、子列条件与单调收敛定理", ["p0006", "p0007", "p0008", "p0009", "p0010"]),
        ("linearity", "五、非负线性与逐项积分", ["p0011", "p0012"]),
        ("layer", "六、层饼公式", []),
        ("blank", "原稿第 13 页", ["p0013"]),
    ]
    present = [item for item in headings if any(p in scan for p in item[2]) or (item[0] == "layer" and "p0006" in scan)]
    study.add("S-toc", "## 目录\n\n" + "\n".join(f"- [{title}](#{key})" for key, title, _ in present))

    for page, units in scan.items():
        source.add(f"T-heading-{page}", f"## 原稿第 {int(page[1:])} 页")
        if not units and page in empty_layouts:
            source.add(f"T-{page}-layout", "［本页空白。］", layout=empty_layouts[page])
        for unit, ref in units:
            original = unit["text"]
            if ref["status"] == "unresolved":
                original += f' 〔{ref["id"]}〕'
            if unit["label"] == "集合连续性等式停在等号":
                original += ' <span style="color:red">【原稿待填】</span>'
            if unit["label"] == "层饼原理待证":
                original += ' <span style="color:red">【原稿待填证明】</span>'
            source.add(f'T-{ref["id"]}', original, origin="source", sources=[ref])
        if page == "p0012":
            source.add("T-p0012-layout", "［旁注下方及页尾留空。］", layout=empty_layouts[page])

    source_by_id = {item["id"]: item for item in sources}
    next_supplement = 0

    def add_study_supplement(supplement, ref):
        nonlocal next_supplement
        next_supplement += 1
        kind, text = supplement["kind"], supplement["text"]
        callout = "\n".join("> " + line if line else ">" for line in text.splitlines())
        identifier = f'S-supp-{next_supplement:03d}'
        related = [ref] + [source_by_id[item] for item in supplement.get("also_sources", [])]
        if len({item["id"] for item in related}) != len(related):
            raise ValueError(f"Duplicate source for {identifier}")
        study.add(identifier, f"> [!info] 【{kind}】\n{callout}", origin="supplement", sources=related, kind=kind)
        for item in related:
            item["study_target_ids"].append(identifier)

    def write_study_set(page, units, supplement_key):
        if not units:
            return
        pending = list(supplements.get(supplement_key, []))
        for unit, ref in units:
            content = unit.get("study_text", unit["text"])
            if ref["status"] == "unresolved":
                content += f' 〔{ref["id"]}〕'
            if unit["label"] == "集合连续性等式停在等号":
                content += ' <span style="color:red">【原稿待填】</span>'
            if unit["label"] == "层饼原理待证":
                content += ' <span style="color:red">【原稿待填证明】</span>'
            study.add(f'S-{ref["id"]}', content, origin="source", sources=[ref])
            for supplement in pending[:]:
                if supplement.get("after") == unit["label"]:
                    add_study_supplement(supplement, ref)
                    pending.remove(supplement)
        for supplement in pending:
            add_study_supplement(supplement, units[-1][1])

    layer_units = []
    for key, title, pages in present:
        study.add(f"S-section-{key}", f'<a id="{key}"></a>\n\n## {title}')
        if key == "layer":
            write_study_set("p0006", layer_units, "layer")
        for page in pages:
            if page not in scan:
                continue
            units = scan[page]
            if not units:
                study.add(f"S-{page}-layout", "［本页空白。］", layout=empty_layouts.get(page))
                continue
            supplement_key = page
            if page == "p0004":
                boundary = next(index for index, (unit, _) in enumerate(units) if unit["label"] == "性质")
                if key == "definition":
                    units, supplement_key = units[:boundary], "p0004-definition"
                else:
                    units = units[boundary:]
            if page == "p0006":
                for index, (unit, _) in enumerate(units):
                    if "MCT" in unit["text"] and ("Levi" in unit["text"] or "单调" in unit["text"]):
                        layer_units, units = units[:index], units[index:]
                        break
            write_study_set(page, units, supplement_key)
            if page == "p0012":
                study.add("S-p0012-layout", "［原稿旁注下方留空。］", layout=empty_layouts[page])

    source.save()
    study.save()
    authors = ["/root/ra13_author", "/root"]
    artifacts = [
        {"id": "transcription", "path": source.path.name, "kind": "transcription", "format": "text", "sha256": sha_file(source.path)},
        {"id": "study", "path": study.path.name, "kind": "study", "format": "text", "sha256": sha_file(study.path)},
        {"id": "editorial", "path": editorial.name, "kind": "evidence", "format": "text", "sha256": sha_file(editorial)},
    ]
    for name in ("terminology.md", "recoveries.md", "math-checks.md"):
        path = project / name
        if path.exists():
            artifacts.append({"id": path.stem, "path": path.name, "kind": "evidence", "format": "text", "sha256": sha_file(path)})
    extra = project / "integration" / "audit-evidence.json"
    if extra.exists():
        payload = read(extra)
        artifacts.extend(payload.get("artifacts", []))
        recoveries.extend(payload.get("recoveries", []))
        issues.extend(payload.get("issues", []))
    ledger = {"schema_version": "1.0", "manifest_sha256": sha_file(project / "manifest.json"), "authors": authors,
              "artifacts": artifacts, "source_units": sources, "target_units": targets, "old_units": [],
              "region_checks": region_checks, "recoveries": recoveries, "issues": issues,
              "final_rounds": [], "page_checks": checks}
    write(project / "ledger.json", ledger)
    print(f"{len(read_pages)} pages; {len(sources)} source units; {len(targets)} target units; {len(issues)} issues")


if __name__ == "__main__":
    main()
