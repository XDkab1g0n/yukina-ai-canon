#!/usr/bin/env python3
"""Compile validated canon/ files into AI-ready dist/ bundles and manifest.json."""

from __future__ import annotations

import json
import pathlib
import re
import sys

SCRIPTS_DIR = pathlib.Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from validate import ROOT, validate_canon

DIST_DIR = ROOT / "dist"

CORE_CHAR_ORDER = [
    "sakuya-yukina",
    "sakuya-yukina-loadout",
    "navigator",
    "nekoyashiki-kanade",
    "yamanashi-ruri",
    "todo-jessica",
    "sonoya-sayo",
    "hoshino-natsune",
]

CONSTITUTION_HEADER = """# 《朔夜雪奈／ZERO NIGHT》現在篇 AI 專用設定集（{bundle_name}）

> **時間基準**：2080 年代新東京，朔夜雪奈 18 歲、私立神山高中三年 C 班開學後五月起。  
> **正典憲法**：  
> 1. **純自然人鐵律**：`@sakuya-yukina` 為 100% 自然人（149cm/38kg），無義體、晶片或內置能源；所有科技系統皆外置可拆可斷線。  
> 2. **人格統一律**：學生、私人雪奈、銀色幽靈、零夜是同一完整人格的自然切換，禁止寫成多重人格。  
> 3. **自由主體律**：雪奈已正式赦免、解除過去一切拘束，以自由主體與 `@yatagarasu` 簽約；`@yamanashi-ruri` 已奪回自身最高權限，非軍方財產。  
> 4. **秘密知情隔離**：嚴格遵守 `@relationships` 之知情權矩陣，神山師生、地下與防衛省邊界不得未經事件授權任意洩密。  
> 5. **現在篇邊界**：所有已故或前傳人物／設施僅作為記憶錨點，不介入現役舞台調度；所有「刻意留白」事項禁止擅自補完為既定事實。
"""


def _compact_section(doc: dict) -> str:
    meta = doc["meta"]
    parts = [f"`@{meta['id']}`"]
    aliases = meta.get("aliases") or []
    if aliases:
        parts.append("別名：" + "／".join(aliases))
    if meta.get("affiliations"):
        parts.append("所屬：" + ", ".join(meta["affiliations"]))
    if meta.get("role"):
        parts.append("定位：" + meta["role"])
    meta_banner = "> **ID**：" + "｜".join(parts)

    lines = doc["body"].splitlines()
    # Insert compact metadata quote right after H1 line
    out_lines: list[str] = []
    inserted = False
    for line in lines:
        out_lines.append(line)
        if not inserted and line.startswith("# "):
            out_lines.append("")
            out_lines.append(meta_banner)
            inserted = True
    return "\n".join(out_lines).strip()


def _order_docs(docs: list[dict]) -> list[dict]:
    by_id = {d["meta"]["id"]: d for d in docs}
    ordered: list[dict] = []

    for fixed_id in ("world", "yatagarasu", "ouroboros", "locations", "relationships"):
        if fixed_id in by_id:
            ordered.append(by_id[fixed_id])

    for cid in CORE_CHAR_ORDER:
        if cid in by_id:
            ordered.append(by_id[cid])

    for tier in ("yatagarasu", "ouroboros", "supporting"):
        tier_docs = sorted(
            (d for d in docs if d["meta"].get("tier") == tier),
            key=lambda x: x["meta"]["id"],
        )
        ordered.extend(tier_docs)

    return ordered


def _extract_locations(locations_doc: dict | None) -> list[dict[str, str]]:
    if not locations_doc:
        return []
    result: list[dict[str, str]] = []
    for sec in re.split(r"(?m)^##\s+", locations_doc["body"])[1:]:
        title = sec.splitlines()[0].strip()
        m = re.search(r"^- \*\*ID\*\*：`@(loc:[a-z0-9-]+)`", sec, re.MULTILINE)
        if m:
            result.append({"id": m.group(1), "name": title})
    return result


def build_all() -> int:
    errors, docs, _ = validate_canon()
    if errors:
        print("Build aborted due to validation errors:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    DIST_DIR.mkdir(parents=True, exist_ok=True)
    ordered = _order_docs(docs)
    by_id = {d["meta"]["id"]: d for d in ordered}

    # 1. Build dist/canon-full.md
    full_chunks = [CONSTITUTION_HEADER.format(bundle_name="全量標準版")]
    for d in ordered:
        full_chunks.append("\n---\n\n" + _compact_section(d))
    full_text = "\n".join(full_chunks).strip() + "\n"
    full_path = DIST_DIR / "canon-full.md"
    full_path.write_text(full_text, encoding="utf-8")

    # 2. Build dist/canon-core.md
    core_ids = ["world", "yatagarasu", "ouroboros", "locations", "relationships", *CORE_CHAR_ORDER]
    core_chunks = [CONSTITUTION_HEADER.format(bundle_name="輕量核心版")]
    for cid in core_ids:
        if cid in by_id:
            core_chunks.append("\n---\n\n" + _compact_section(by_id[cid]))

    other_chars = [
        d for d in ordered if d["meta"]["type"] == "character" and d["meta"]["tier"] != "core"
    ]
    roster_lines = [
        "\n---\n\n# 其他現役角色速查表",
        "",
        "| ID | 名稱 | 別名／代號 | 陣營層級 | 定位與一句核心特色 |",
        "|---|---|---|---|---|",
    ]
    for d in other_chars:
        m = d["meta"]
        aliases = "／".join(m.get("aliases") or []) or "—"
        roster_lines.append(
            f"| `@{m['id']}` | {m['name']} | {aliases} | {m['tier']} | {m['summary']} |"
        )
    core_chunks.append("\n".join(roster_lines))
    core_text = "\n".join(core_chunks).strip() + "\n"
    core_path = DIST_DIR / "canon-core.md"
    core_path.write_text(core_text, encoding="utf-8")

    # 3. Build dist/manifest.json
    locations_meta = _extract_locations(by_id.get("locations"))
    manifest = {
        "schema_version": "1.0.0",
        "era": "present-arc-2080s-may-highschool-year3",
        "totals": {
            "canon_files": len(ordered),
            "canon_chars": sum(d["chars"] for d in ordered),
            "locations": len(locations_meta),
            "dist_core_chars": len(core_text),
            "dist_full_chars": len(full_text),
        },
        "entities": [
            {
                **d["meta"],
                "path": d["rel"],
                "chars": d["chars"],
            }
            for d in ordered
        ],
        "locations": locations_meta,
    }
    manifest_path = DIST_DIR / "manifest.json"
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    print(
        f"BUILD SUCCEEDED:\n"
        f"  dist/canon-core.md : {len(core_text):6,d} chars (~{int(len(core_text)*0.65):,} est. tokens)\n"
        f"  dist/canon-full.md : {len(full_text):6,d} chars (~{int(len(full_text)*0.65):,} est. tokens)\n"
        f"  dist/manifest.json : {len(ordered)} entities, {len(locations_meta)} locations"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(build_all())
