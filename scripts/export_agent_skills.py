#!/usr/bin/env python3
"""Export strict agentskills.io-compliant skill directories or ZIP bundles.

The repository stores multilingual skills at:
  skills/<category>/<app>/<lang>/<skill-slug>/SKILL.md
with a globally unique frontmatter `name` (e.g. `photoshop-blend-if`).

Strict Agent Skills loaders (https://agentskills.io/specification) require each
skill directory name to match its frontmatter `name`. This tool exports clean,
spec-compliant skill folders or per-app/per-language ZIP archives without
changing repository source paths or website URLs.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import zipfile
from collections import defaultdict
from pathlib import Path
from typing import Any

from build_index import FRONTMATTER_RE, ROOT, parse_frontmatter

VALID_SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FIXED_ZIP_DATE = (2026, 1, 1, 0, 0, 0)


def rewrite_frontmatter_name(raw_text: str, new_name: str) -> str:
    """Replace `name:` inside YAML frontmatter while preserving body formatting."""
    match = FRONTMATTER_RE.match(raw_text)
    if not match:
        raise ValueError("Missing YAML frontmatter")
    raw_yaml, body = match.group(1), match.group(2)
    updated_yaml, count = re.subn(
        r"^name:\s*.*$",
        f"name: {new_name}",
        raw_yaml,
        count=1,
        flags=re.MULTILINE,
    )
    if count != 1:
        raise ValueError("Could not locate `name:` field in YAML frontmatter")
    return f"---\n{updated_yaml}\n---\n{body}"


def resolve_export_name(skill: dict[str, Any], suffix_lang: bool) -> str:
    base = str(skill["name"]).strip()
    if suffix_lang:
        lang_tag = str(skill["lang"]).lower()
        name = f"{base}-{lang_tag}"
    else:
        name = base
    if not VALID_SKILL_NAME_RE.fullmatch(name) or len(name) > 64:
        raise ValueError(f"Invalid agentskills.io name `{name}` for {skill['id']}")
    return name


def load_catalog() -> dict[str, Any]:
    catalog_path = ROOT / "catalog.json"
    if not catalog_path.exists():
        raise FileNotFoundError("catalog.json not found; run `python3 scripts/build_index.py` first")
    return json.loads(catalog_path.read_text(encoding="utf-8"))


def export_directory(
    skills: list[dict[str, Any]],
    out_dir: Path,
    suffix_lang: bool = False,
    clean: bool = False,
) -> int:
    if clean and out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    seen_names: set[str] = set()
    for skill in sorted(skills, key=lambda s: (s["app"], s["lang"], s["slug"])):
        export_name = resolve_export_name(skill, suffix_lang=suffix_lang)
        if export_name in seen_names:
            raise ValueError(
                f"Duplicate skill name `{export_name}` in export. Pass --lang <en|zh-CN> or --suffix-lang."
            )
        seen_names.add(export_name)

        src_file = ROOT / skill["path"]
        raw_text = src_file.read_text(encoding="utf-8")
        if export_name != skill["name"]:
            raw_text = rewrite_frontmatter_name(raw_text, export_name)

        # Verify frontmatter name == folder name
        fm, _ = parse_frontmatter(raw_text, src_file)
        if fm.get("name") != export_name:
            raise ValueError(f"Verification failed: frontmatter name `{fm.get('name')}` != `{export_name}`")

        dest_skill_dir = out_dir / export_name
        if dest_skill_dir.exists():
            shutil.rmtree(dest_skill_dir)
        dest_skill_dir.mkdir(parents=True, exist_ok=True)
        (dest_skill_dir / "SKILL.md").write_text(raw_text, encoding="utf-8")

        assets_dir = src_file.parent / "assets"
        if assets_dir.is_dir():
            shutil.copytree(assets_dir, dest_skill_dir / "assets")

    return len(seen_names)


def export_app_zips(
    catalog: dict[str, Any],
    zip_dir: Path,
    app_filter: set[str] | None = None,
    lang_filter: set[str] | None = None,
) -> dict[tuple[str, str], Path]:
    """Build deterministic per-app, per-language agentskills.io ZIP archives."""
    zip_dir.mkdir(parents=True, exist_ok=True)
    grouped: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for skill in catalog["skills"]:
        if app_filter and skill["app"] not in app_filter:
            continue
        if lang_filter and skill["lang"] not in lang_filter:
            continue
        grouped[(skill["app"], skill["lang"])].append(skill)

    written: dict[tuple[str, str], Path] = {}
    for (app_id, lang), group_skills in sorted(grouped.items()):
        archive_path = zip_dir / f"{app_id}-{lang}.zip"
        seen_names: set[str] = set()
        with zipfile.ZipFile(archive_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
            for skill in sorted(group_skills, key=lambda s: s["slug"]):
                export_name = resolve_export_name(skill, suffix_lang=False)
                if export_name in seen_names:
                    raise ValueError(f"Duplicate skill name `{export_name}` in {app_id}/{lang}")
                seen_names.add(export_name)

                src_file = ROOT / skill["path"]
                raw_bytes = src_file.read_bytes()
                info = zipfile.ZipInfo(f"{export_name}/SKILL.md", date_time=FIXED_ZIP_DATE)
                info.compress_type = zipfile.ZIP_DEFLATED
                zf.writestr(info, raw_bytes)

                assets_dir = src_file.parent / "assets"
                if assets_dir.is_dir():
                    for asset in sorted(p for p in assets_dir.rglob("*") if p.is_file()):
                        rel = asset.relative_to(assets_dir).as_posix()
                        a_info = zipfile.ZipInfo(f"{export_name}/assets/{rel}", date_time=FIXED_ZIP_DATE)
                        a_info.compress_type = zipfile.ZIP_DEFLATED
                        zf.writestr(a_info, asset.read_bytes())
        written[(app_id, lang)] = archive_path
    return written


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Export strict agentskills.io-compliant skill folders or ZIP archives."
    )
    parser.add_argument(
        "--app",
        action="append",
        help="App ID to export (repeatable, e.g. --app photoshop --app blender). Omit for all apps.",
    )
    parser.add_argument(
        "--lang",
        default="en",
        help="Language code to export (e.g. en, zh-CN, or `all`). Default: en.",
    )
    parser.add_argument(
        "--suffix-lang",
        action="store_true",
        help="Append `-<lang>` to exported folder and frontmatter name (auto-enabled when --lang all).",
    )
    parser.add_argument(
        "--out",
        type=Path,
        help="Destination directory for unpacked agentskills.io skill folders.",
    )
    parser.add_argument(
        "--clean",
        action="store_true",
        help="Remove existing contents of --out before exporting.",
    )
    parser.add_argument(
        "--zip-dir",
        type=Path,
        help="Output directory for per-app, per-language ZIP archives.",
    )
    args = parser.parse_args()

    if not args.out and not args.zip_dir:
        parser.error("Provide at least one of --out or --zip-dir")

    catalog = load_catalog()
    app_filter = set(args.app) if args.app else None
    lang_filter = None if args.lang == "all" else {args.lang}

    if args.out:
        selected = [
            s
            for s in catalog["skills"]
            if (not app_filter or s["app"] in app_filter)
            and (not lang_filter or s["lang"] in lang_filter)
        ]
        if not selected:
            print("No skills matched the requested filters.", file=sys.stderr)
            return 1
        suffix_lang = args.suffix_lang or (args.lang == "all")
        count = export_directory(selected, args.out, suffix_lang=suffix_lang, clean=args.clean)
        print(f"Exported {count} spec-compliant skills to {args.out}")

    if args.zip_dir:
        written = export_app_zips(catalog, args.zip_dir, app_filter=app_filter, lang_filter=lang_filter)
        print(f"Built {len(written)} per-app agentskills.io ZIP archives in {args.zip_dir}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
