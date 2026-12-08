#!/usr/bin/env python3
"""Zero-dependency validator for yukina-ai-canon."""

from __future__ import annotations

import pathlib
import re
import sys
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parent.parent
CANON_DIR = ROOT / "canon"

VALID_TYPES = {"world", "locations", "relationships", "organization", "character", "loadout"}
VALID_TIERS = {"core", "yatagarasu", "ouroboros", "supporting"}
VALID_AFFILIATIONS = {
    "kamiyama-high-school",
    "yatagarasu",
    "ouroboros",
    "echo-chamber",
    "mod",
    "independent",
}

COMMON_FIELDS = ("id", "type", "name", "summary", "tags", "refs")
TYPE_EXTRA_FIELDS = {
    "character": ("name_en", "aliases", "tier", "affiliations", "role"),
    "organization": ("name_en", "aliases"),
    "loadout": ("owner",),
}

REQUIRED_SECTIONS = {
    "world": [
        "時間與舞台基準",
        "科技、AI 與醫療",
        "超常力量與戰力分級",
        "權力格局（國家・企業・地下）",
        "都市日常與共學制度",
        "正典鐵律與刻意留白",
    ],
    "relationships": [
        "秘密身分知情權矩陣",
        "稱呼與暱稱速查表",
        "核心圈與團體化學反應",
    ],
    "organization": [
        "性質與架構",
        "運作規則與權限",
        "與主角群的關係與保密邊界",
        "組織文化與成員索引",
    ],
    "loadout": [
        "系統原則與樞紐權限",
        "跨身分共用武裝",
        "銀色幽靈武裝與服裝",
        "零夜武裝與服裝",
        "愛車「夜巡者」",
    ],
}

CHARACTER_REQUIRED_BASE = ["基本檔案", "性格與行為邏輯", "聲線與互動錨點", "人際與立場", "演繹約束"]
CHARACTER_ABILITY_ALTS = {"能力、戰鬥與裝備", "專業能力與邊界"}

FORBIDDEN_LITERALS = [
    "版本沿革",
    "現行正典",
    "正式升格",
    "歷史來源",
    "舊稿",
    "本目錄採混合式",
    "總結（在故事裡的用途）",
    "喪鐘前期",
    "喪鐘中期",
    "喪鐘後期",
    "第一次黃金期",
    "第二黃金期",
]

FORBIDDEN_REGEXES = [
    (re.compile(r"\bv\d+\.\d+\b"), "legacy version tag (vX.Y)"),
    (re.compile(r"第\s*\d+(?:\.\d+)?\s*節"), "legacy numbered section ref (第X節)"),
    (re.compile(r"\bQ\d{1,2}\b"), "drafting Q&A round code (Q1-Q27)"),
    (re.compile(r"\.\./(?:history|world|characters|organizations|locations)/"), "legacy relative path"),
    (re.compile(r"\{#loc:[a-z0-9-]+\}"), "invalid {#loc:...} heading anchor"),
]


def _unquote(raw: str) -> str:
    raw = raw.strip()
    if len(raw) >= 2 and ((raw[0] == '"' and raw[-1] == '"') or (raw[0] == "'" and raw[-1] == "'")):
        return raw[1:-1]
    return raw


def _parse_value(raw: str) -> Any:
    raw = raw.strip()
    if raw.startswith("[") and raw.endswith("]"):
        inner = raw[1:-1].strip()
        if not inner:
            return []
        items = []
        buf = []
        in_quote = None
        for ch in inner:
            if ch in ('"', "'"):
                if in_quote is None:
                    in_quote = ch
                elif in_quote == ch:
                    in_quote = None
                buf.append(ch)
            elif ch == "," and in_quote is None:
                items.append(_unquote("".join(buf)))
                buf = []
            else:
                buf.append(ch)
        if buf:
            items.append(_unquote("".join(buf)))
        return [x for x in items if x != ""]
    return _unquote(raw)


def parse_frontmatter(text: str, rel_path: str = "<memory>") -> tuple[dict[str, Any], str]:
    """Parse single-line YAML frontmatter and return (metadata, body)."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError(f"{rel_path}: missing starting '---' frontmatter fence")
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        raise ValueError(f"{rel_path}: missing closing '---' frontmatter fence")

    meta: dict[str, Any] = {}
    for line_no, raw_line in enumerate(lines[1:end_idx], start=2):
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if ":" not in stripped:
            raise ValueError(f"{rel_path}:{line_no}: invalid frontmatter line '{stripped}'")
        key, val = stripped.split(":", 1)
        key = key.strip()
        if not re.match(r"^[a-z_][a-z0-9_]*$", key):
            raise ValueError(f"{rel_path}:{line_no}: invalid YAML key '{key}'")
        meta[key] = _parse_value(val)

    body = "\n".join(lines[end_idx + 1 :]).lstrip("\n")
    return meta, body


def validate_canon() -> tuple[list[str], list[dict[str, Any]], set[str]]:
    errors: list[str] = []
    docs: list[dict[str, Any]] = []
    valid_ids: set[str] = set()
    loc_ids: set[str] = set()

    if not CANON_DIR.is_dir():
        return [f"Missing canon directory: {CANON_DIR}"], docs, valid_ids

    md_files = sorted(CANON_DIR.rglob("*.md"))
    if not md_files:
        return ["No markdown files found under canon/"], docs, valid_ids

    for path in md_files:
        rel = str(path.relative_to(ROOT))
        text = path.read_text(encoding="utf-8")
        try:
            meta, body = parse_frontmatter(text, rel)
        except ValueError as exc:
            errors.append(str(exc))
            continue

        # Required common fields
        for field in COMMON_FIELDS:
            if field not in meta:
                errors.append(f"{rel}: missing frontmatter field '{field}'")

        doc_id = meta.get("id")
        doc_type = meta.get("type")
        if not isinstance(doc_id, str) or not re.match(r"^[a-z0-9-]+$", doc_id):
            errors.append(f"{rel}: invalid id '{doc_id}'")
        else:
            if doc_id != path.stem:
                errors.append(f"{rel}: id '{doc_id}' does not match filename stem '{path.stem}'")
            if doc_id in valid_ids:
                errors.append(f"{rel}: duplicate id '{doc_id}'")
            valid_ids.add(doc_id)

        if doc_type not in VALID_TYPES:
            errors.append(f"{rel}: invalid type '{doc_type}'")
        else:
            for field in TYPE_EXTRA_FIELDS.get(doc_type, ()):
                if field not in meta:
                    errors.append(f"{rel}: missing {doc_type} frontmatter field '{field}'")

        for list_field in ("tags", "refs"):
            if list_field in meta and not isinstance(meta[list_field], list):
                errors.append(f"{rel}: '{list_field}' must be an inline YAML list [...]")

        if doc_type == "character":
            tier = meta.get("tier")
            if tier not in VALID_TIERS:
                errors.append(f"{rel}: invalid tier '{tier}'")
            affs = meta.get("affiliations")
            if not isinstance(affs, list) or not affs:
                errors.append(f"{rel}: 'affiliations' must be a non-empty list")
            else:
                bad_affs = [a for a in affs if a not in VALID_AFFILIATIONS]
                if bad_affs:
                    errors.append(f"{rel}: invalid affiliations {bad_affs}")
            if not isinstance(meta.get("aliases"), list):
                errors.append(f"{rel}: 'aliases' must be a list")

        if doc_type == "organization" and not isinstance(meta.get("aliases"), list):
            errors.append(f"{rel}: 'aliases' must be a list")

        if doc_type == "loadout" and meta.get("owner") != "sakuya-yukina":
            errors.append(f"{rel}: loadout owner must be 'sakuya-yukina'")

        # Markdown structure checks
        body_lines = body.splitlines()
        h1_titles: list[str] = []
        h2_titles: list[str] = []
        prev_level = 0
        in_code = False

        for line_idx, line in enumerate(body_lines, start=1):
            if line.strip().startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                continue

            # Bullet check
            if re.match(r"^\s*\*\s+", line):
                errors.append(f"{rel}: body line {line_idx} uses '* ' bullet instead of '- '")

            m_head = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
            if m_head:
                level = len(m_head.group(1))
                title = m_head.group(2)
                if level > 3:
                    errors.append(f"{rel}: heading level H{level} forbidden in canon/ ('{title}')")
                if prev_level > 0 and level > prev_level + 1:
                    errors.append(f"{rel}: skipped heading level from H{prev_level} to H{level} ('{title}')")
                prev_level = level
                if level == 1:
                    h1_titles.append(title)
                elif level == 2:
                    h2_titles.append(title)

        if len(h1_titles) != 1:
            errors.append(f"{rel}: expected exactly 1 H1 title, found {len(h1_titles)}")
        else:
            h1 = h1_titles[0]
            if re.match(r"^\d+\.", h1):
                errors.append(f"{rel}: H1 has numbered prefix '{h1}'")
            if re.match(r"^[a-z0-9 -]+$", h1):
                errors.append(f"{rel}: H1 is a lowercase English slug '{h1}'")

        # Required sections per type
        if doc_type in REQUIRED_SECTIONS:
            for req in REQUIRED_SECTIONS[doc_type]:
                if req not in h2_titles:
                    errors.append(f"{rel}: missing required '## {req}' section")
        elif doc_type == "character":
            if not any(line.startswith("> **角色靈魂**：") for line in body_lines):
                errors.append(f"{rel}: missing '> **角色靈魂**：...' anchor line")
            for req in CHARACTER_REQUIRED_BASE:
                if req not in h2_titles:
                    errors.append(f"{rel}: missing required '## {req}' section")
            if not any(alt in h2_titles for alt in CHARACTER_ABILITY_ALTS):
                errors.append(f"{rel}: missing '## 能力、戰鬥與裝備' or '## 專業能力與邊界'")
            if not any(line.strip().startswith("- **必守**：") for line in body_lines):
                errors.append(f"{rel}: missing '- **必守**：' under 演繹約束")
            if not any(line.strip().startswith("- **禁止**：") for line in body_lines):
                errors.append(f"{rel}: missing '- **禁止**：' under 演繹約束")
        elif doc_type == "locations":
            sections = re.split(r"(?m)^##\s+", body)
            loc_sections = sections[1:]
            if len(loc_sections) < 9:
                errors.append(f"{rel}: expected at least 9 location sections, found {len(loc_sections)}")
            for sec in loc_sections:
                sec_title = sec.splitlines()[0].strip()
                m_loc = re.search(r"^- \*\*ID\*\*：`@(loc:[a-z0-9-]+)`", sec, re.MULTILINE)
                if not m_loc:
                    errors.append(f"{rel}: location '{sec_title}' missing '- **ID**：`@loc:<slug>`'")
                else:
                    lid = m_loc.group(1)
                    if lid in loc_ids:
                        errors.append(f"{rel}: duplicate location ID '{lid}'")
                    loc_ids.add(lid)
                for lbl in ("定位與地點", "感官與氛圍", "關鍵區域與暗流", "常駐人物與規則"):
                    if f"- **{lbl}**：" not in sec:
                        errors.append(f"{rel}: location '{sec_title}' missing '- **{lbl}**：'")

        # Forbidden legacy patterns
        for lit in FORBIDDEN_LITERALS:
            if lit in text:
                errors.append(f"{rel}: contains forbidden legacy text '{lit}'")
        for pat, desc in FORBIDDEN_REGEXES:
            m_bad = pat.search(text)
            if m_bad:
                errors.append(f"{rel}: contains {desc}: '{m_bad.group(0)}'")

        docs.append(
            {
                "path": path,
                "rel": rel,
                "meta": meta,
                "body": body,
                "chars": len(text),
                "body_chars": len(body),
            }
        )

    all_resolvable = valid_ids | loc_ids

    # Cross-reference validation across canon files
    for doc in docs:
        rel = doc["rel"]
        meta = doc["meta"]
        for ref_id in meta.get("refs", []):
            if ref_id not in all_resolvable:
                errors.append(f"{rel}: unresolved frontmatter ref '{ref_id}'")
        for m in re.finditer(r"`@([a-z0-9:-]+)`", doc["body"]):
            token = m.group(1)
            if token not in all_resolvable:
                errors.append(f"{rel}: unresolved inline ref '`@{token}`'")

    # Validate AI_INDEX.md references if present
    ai_index_path = ROOT / "AI_INDEX.md"
    if ai_index_path.is_file():
        ai_text = ai_index_path.read_text(encoding="utf-8")
        for m in re.finditer(r"`@([a-z0-9:-]+)`", ai_text):
            token = m.group(1)
            if token not in all_resolvable:
                errors.append(f"AI_INDEX.md: unresolved inline ref '`@{token}`'")

    return errors, docs, all_resolvable


def main() -> int:
    errors, docs, all_resolvable = validate_canon()
    if errors:
        print(f"VALIDATION FAILED ({len(errors)} error(s)):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    by_type: dict[str, list[dict[str, Any]]] = {}
    total_chars = 0
    for d in docs:
        t = d["meta"]["type"]
        if t == "character":
            t = f"character/{d['meta']['tier']}"
        by_type.setdefault(t, []).append(d)
        total_chars += d["chars"]

    print(f"VALIDATION PASSED: {len(docs)} canon files, {len(all_resolvable)} resolvable IDs.")
    print(f"Total canon size: {total_chars:,} chars (~{int(total_chars * 0.65):,} est. tokens)")
    for grp, items in sorted(by_type.items()):
        c = sum(x["chars"] for x in items)
        print(f"  {grp:22s}: {len(items):2d} file(s), {c:6,d} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
