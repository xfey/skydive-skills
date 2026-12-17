#!/usr/bin/env python3
"""Validate skills and generate the README directories, indexes and catalogs."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from html import escape
from pathlib import Path
from typing import Any

try:
    import yaml  # type: ignore
except ImportError:
    yaml = None

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"

REPO_OWNER = "xfey"
REPO_NAME = "skydive-skills"
SITE_BASE_URL = f"https://{REPO_OWNER}.github.io/{REPO_NAME}"
PUBLIC_SITE_URL = "https://skydive-skills.com"
RAW_BASE_URL = f"https://raw.githubusercontent.com/{REPO_OWNER}/{REPO_NAME}/main"

CATEGORIES: dict[str, dict[str, str]] = {
    "image": {"en": "Image Editing", "zh-CN": "图像处理"},
    "design": {"en": "Design & UI", "zh-CN": "矢量与 UI 设计"},
    "video": {"en": "Video & VFX", "zh-CN": "视频剪辑与后期"},
    "3d": {"en": "3D & CAD", "zh-CN": "3D 建模与渲染"},
    "audio": {"en": "Audio & Music", "zh-CN": "音频与音乐制作"},
    "office": {"en": "Office & Docs", "zh-CN": "办公与演示"},
    "productivity": {"en": "Productivity & Notes", "zh-CN": "效率与笔记"},
    "data": {"en": "Data & Analytics", "zh-CN": "数据分析与可视化"},
    "dev": {"en": "Developer GUI Tools", "zh-CN": "开发与调试工具"},
    "system": {"en": "OS & Utilities", "zh-CN": "系统与效率工具"},
    "web": {"en": "Web & Cloud", "zh-CN": "网页与云服务"},
    "games": {"en": "Games", "zh-CN": "游戏"},
}

LANG_LABELS: dict[str, str] = {
    "en": "English",
    "zh-CN": "简体中文",
    "ja": "日本語",
    "ko": "한국어",
}

REQUIRED_SKILL_FIELDS = [
    "name",
    "title",
    "description",
    "app",
    "app_name",
    "category",
    "lang",
    "os",
    "tags",
]

FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n(.*)$", re.DOTALL)
VALID_SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
MD_IMAGE_RE = re.compile(r"!\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HTML_IMG_RE = re.compile(r'<img[^>]+src=["\']([^"\']+)["\']', re.IGNORECASE)


def parse_frontmatter(text: str, path: Path) -> tuple[dict[str, Any], str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        raise ValueError(f"{path}: missing YAML frontmatter delimited by ---")
    raw_yaml, body = match.group(1), match.group(2)
    if yaml is not None:
        data = yaml.safe_load(raw_yaml)
    else:
        raise RuntimeError("PyYAML is required: pip install pyyaml")
    if not isinstance(data, dict):
        raise ValueError(f"{path}: YAML frontmatter must parse to a mapping")
    return data, body


def validate_skill_images(skill_path: Path, body: str) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    assets: list[str] = []
    seen: set[str] = set()
    urls = MD_IMAGE_RE.findall(body) + HTML_IMG_RE.findall(body)
    for raw_url in urls:
        if raw_url.startswith(("http://", "https://", "data:")):
            continue
        clean_url = raw_url.split("#", 1)[0].split("?", 1)[0]
        target = (skill_path.parent / clean_url).resolve()
        if not target.exists():
            errors.append(f"{skill_path.relative_to(ROOT)}: broken image link `{raw_url}`")
            continue
        if target.stat().st_size == 0:
            errors.append(f"{skill_path.relative_to(ROOT)}: empty image file `{raw_url}`")
            continue
        rel_asset = target.relative_to(ROOT).as_posix()
        if rel_asset not in seen:
            seen.add(rel_asset)
            assets.append(rel_asset)
    return assets, errors


def collect_data(strict_parity: bool = True) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[str]]:
    errors: list[str] = []
    apps: list[dict[str, Any]] = []
    skills: list[dict[str, Any]] = []
    seen_skill_names: dict[tuple[str, str], str] = {}

    if not SKILLS_DIR.exists():
        return apps, skills, errors

    for category_dir in sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir()):
        category_id = category_dir.name
        if category_id not in CATEGORIES:
            errors.append(f"Unknown category directory: {category_dir.relative_to(ROOT)}")

        for app_dir in sorted(p for p in category_dir.iterdir() if p.is_dir()):
            app_id = app_dir.name
            app_json_path = app_dir / "app.json"
            icon_path = app_dir / "icon.svg"

            if not app_json_path.exists():
                errors.append(f"Missing {app_json_path.relative_to(ROOT)}")
                continue
            if not icon_path.exists():
                errors.append(f"Missing {icon_path.relative_to(ROOT)}")

            try:
                app_meta = json.loads(app_json_path.read_text(encoding="utf-8"))
            except Exception as exc:
                errors.append(f"Invalid JSON in {app_json_path.relative_to(ROOT)}: {exc}")
                continue

            if app_meta.get("id") != app_id:
                errors.append(
                    f"{app_json_path.relative_to(ROOT)}: id `{app_meta.get('id')}` != dir `{app_id}`"
                )
            if app_meta.get("category") != category_id:
                errors.append(
                    f"{app_json_path.relative_to(ROOT)}: category `{app_meta.get('category')}` != dir `{category_id}`"
                )

            lang_dirs = sorted(
                p for p in app_dir.iterdir() if p.is_dir() and not p.name.startswith(".") and p.name != "assets"
            )
            slugs_by_lang: dict[str, set[str]] = {}
            app_languages: list[str] = []
            app_skills: list[dict[str, Any]] = []

            for lang_dir in lang_dirs:
                lang = lang_dir.name
                app_languages.append(lang)
                slugs_by_lang[lang] = set()

                for skill_dir in sorted(p for p in lang_dir.iterdir() if p.is_dir()):
                    skill_slug = skill_dir.name
                    skill_file = skill_dir / "SKILL.md"
                    if not skill_file.exists():
                        errors.append(f"Missing {skill_file.relative_to(ROOT)}")
                        continue

                    try:
                        fm, body = parse_frontmatter(skill_file.read_text(encoding="utf-8"), skill_file)
                    except Exception as exc:
                        errors.append(str(exc))
                        continue

                    for field in REQUIRED_SKILL_FIELDS:
                        if field not in fm or fm[field] in (None, "", []):
                            errors.append(f"{skill_file.relative_to(ROOT)}: missing required field `{field}`")

                    if fm.get("category") != category_id:
                        errors.append(
                            f"{skill_file.relative_to(ROOT)}: frontmatter category `{fm.get('category')}` != `{category_id}`"
                        )
                    if fm.get("app") != app_id:
                        errors.append(
                            f"{skill_file.relative_to(ROOT)}: frontmatter app `{fm.get('app')}` != `{app_id}`"
                        )
                    if fm.get("lang") != lang:
                        errors.append(
                            f"{skill_file.relative_to(ROOT)}: frontmatter lang `{fm.get('lang')}` != `{lang}`"
                        )

                    skill_name = str(fm.get("name", "")).strip()
                    if skill_name:
                        if not VALID_SKILL_NAME_RE.fullmatch(skill_name) or len(skill_name) > 64:
                            errors.append(
                                f"{skill_file.relative_to(ROOT)}: invalid skill name `{skill_name}` "
                                "(must be lowercase alphanumeric + hyphens, <= 64 chars)"
                            )
                        name_key = (lang, skill_name)
                        if name_key in seen_skill_names:
                            errors.append(
                                f"{skill_file.relative_to(ROOT)}: duplicate skill name `{skill_name}` for lang `{lang}` "
                                f"(already used by {seen_skill_names[name_key]})"
                            )
                        else:
                            seen_skill_names[name_key] = skill_file.relative_to(ROOT).as_posix()

                    assets, img_errors = validate_skill_images(skill_file, body)
                    errors.extend(img_errors)

                    rel_path = skill_file.relative_to(ROOT).as_posix()
                    web_path = f"{skill_file.parent.relative_to(ROOT).as_posix()}/"
                    slugs_by_lang[lang].add(skill_slug)
                    app_skills.append(
                        {
                            "id": f"{app_id}/{lang}/{skill_slug}",
                            "slug": skill_slug,
                            "name": str(fm.get("name", "")),
                            "title": str(fm.get("title", skill_slug)),
                            "description": str(fm.get("description", "")),
                            "app": app_id,
                            "appName": str(fm.get("app_name", app_meta.get("name", app_id))),
                            "appVersion": str(fm.get("app_version", "")),
                            "category": category_id,
                            "lang": lang,
                            "os": fm.get("os", []),
                            "tags": fm.get("tags", []),
                            "sources": fm.get("sources", []),
                            "path": rel_path,
                            "rawUrl": f"{RAW_BASE_URL}/{rel_path}",
                            "webPath": web_path,
                            "webUrl": f"{SITE_BASE_URL}/{web_path}",
                            "assets": assets,
                            "imageCount": len(assets),
                        }
                    )

            union_slugs = set().union(*slugs_by_lang.values()) if slugs_by_lang else set()
            if strict_parity and len(slugs_by_lang) > 1:
                for lang, lang_slugs in slugs_by_lang.items():
                    missing = sorted(union_slugs - lang_slugs)
                    if missing:
                        errors.append(
                            f"Multilingual parity mismatch in {category_id}/{app_id}/{lang}: missing {missing}"
                        )

            raw_sections = app_meta.get("sections")
            normalized_sections: list[dict[str, Any]] = []
            slug_to_section: dict[str, str] = {}
            if raw_sections is not None:
                if not isinstance(raw_sections, list) or not raw_sections:
                    errors.append(f"{app_json_path.relative_to(ROOT)}: `sections` must be a non-empty list")
                else:
                    seen_section_ids: set[str] = set()
                    seen_section_slugs: set[str] = set()
                    required_langs = sorted({"en", *app_languages})
                    for idx, sec in enumerate(raw_sections):
                        if not isinstance(sec, dict):
                            errors.append(f"{app_json_path.relative_to(ROOT)}: sections[{idx}] must be an object")
                            continue
                        sec_id = str(sec.get("id", "")).strip()
                        if not sec_id or not VALID_SKILL_NAME_RE.fullmatch(sec_id):
                            errors.append(
                                f"{app_json_path.relative_to(ROOT)}: sections[{idx}].id `{sec_id}` "
                                "must be a lowercase hyphenated slug"
                            )
                        elif sec_id in seen_section_ids:
                            errors.append(f"{app_json_path.relative_to(ROOT)}: duplicate section id `{sec_id}`")
                        else:
                            seen_section_ids.add(sec_id)

                        sec_title = sec.get("title")
                        if not isinstance(sec_title, dict):
                            errors.append(
                                f"{app_json_path.relative_to(ROOT)}: section `{sec_id or idx}` missing `title` object"
                            )
                            sec_title = {}
                        else:
                            for req_lang in required_langs:
                                if not str(sec_title.get(req_lang, "")).strip():
                                    errors.append(
                                        f"{app_json_path.relative_to(ROOT)}: section `{sec_id or idx}` "
                                        f"missing title for `{req_lang}`"
                                    )

                        sec_skills = sec.get("skills")
                        if not isinstance(sec_skills, list) or not sec_skills:
                            errors.append(
                                f"{app_json_path.relative_to(ROOT)}: section `{sec_id or idx}` "
                                "must have a non-empty `skills` list"
                            )
                            sec_skills = []

                        clean_slugs: list[str] = []
                        for slug in sec_skills:
                            slug_str = str(slug).strip()
                            if slug_str not in union_slugs:
                                errors.append(
                                    f"{app_json_path.relative_to(ROOT)}: section `{sec_id or idx}` "
                                    f"references unknown skill `{slug_str}`"
                                )
                            elif slug_str in seen_section_slugs:
                                errors.append(
                                    f"{app_json_path.relative_to(ROOT)}: skill `{slug_str}` listed in multiple sections"
                                )
                            else:
                                seen_section_slugs.add(slug_str)
                                slug_to_section[slug_str] = sec_id
                                clean_slugs.append(slug_str)

                        normalized_sections.append(
                            {
                                "id": sec_id,
                                "title": {k: str(v).strip() for k, v in sec_title.items()},
                                "skills": clean_slugs,
                            }
                        )

                    missing_from_sections = sorted(union_slugs - seen_section_slugs)
                    if missing_from_sections:
                        errors.append(
                            f"{app_json_path.relative_to(ROOT)}: skills missing from `sections`: {missing_from_sections}"
                        )

            for skill_record in app_skills:
                if slug_to_section:
                    skill_record["section"] = slug_to_section.get(skill_record["slug"], "")
                skills.append(skill_record)

            app_skill_counts = {lang: len(slugs_by_lang.get(lang, set())) for lang in app_languages}
            app_entry: dict[str, Any] = {
                "id": app_id,
                "name": app_meta.get("name", app_id),
                "shortName": app_meta.get("shortName", app_meta.get("name", app_id)),
                "category": category_id,
                "aliases": app_meta.get("aliases", []),
                "description": app_meta.get("description", {}),
                "website": app_meta.get("website", ""),
                "os": app_meta.get("os", ["macos"]),
                "brandColor": app_meta.get("brandColor", "#111827"),
                "icon": icon_path.relative_to(ROOT).as_posix() if icon_path.exists() else "",
                "languages": app_languages,
                "skillCounts": app_skill_counts,
                "uniqueSkillCount": len(union_slugs),
                "indexPath": f"skills/{category_id}/{app_id}/INDEX.md",
            }
            if normalized_sections:
                app_entry["sections"] = normalized_sections
            apps.append(app_entry)

    return apps, skills, errors


def write_if_changed(path: Path, content: str, check_only: bool) -> bool:
    existing = path.read_text(encoding="utf-8") if path.exists() else None
    if existing == content:
        return False
    if not check_only:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    return True


def update_readme_directories(apps: list[dict[str, Any]], check_only: bool) -> list[Path]:
    """Keep the app cards in sync while leaving the hand-written sections intact."""
    start, end = "<!-- apps:start -->", "<!-- apps:end -->"
    changed = []
    for lang, filename in (("en", "README.md"), ("zh-CN", "README.zh-CN.md")):
        path = ROOT / filename
        text = path.read_text(encoding="utf-8")
        if text.count(start) != 1 or text.count(end) != 1 or text.index(start) > text.index(end):
            raise ValueError(f"{filename}: expected one app directory between {start} and {end}")
        before, _, rest = text.partition(start)
        _, _, after = rest.partition(end)

        groups: dict[str, list[str]] = defaultdict(list)
        skill_count = 0
        for app in apps:
            count = app["skillCounts"].get(lang, 0)
            if not count:
                continue
            skill_count += count
            name = escape(app["shortName"])
            icon = f'<img src="./{app["icon"]}" width="16" height="16" alt="" align="absmiddle">'
            app_url = f'{PUBLIC_SITE_URL}/apps/{app["id"]}/'
            # GitHub renders kbd inline-block, keeping each icon, name and count together.
            groups[app["category"]].append(f'<kbd><a href="{app_url}">{icon} {name}</a> {count}</kbd>')

        app_count = sum(len(cards) for cards in groups.values())
        if lang == "zh-CN":
            categories_label = f"{len(groups)} 个分类"
            apps_label = f"{app_count} 款应用 · {skill_count:,}&nbsp;项&nbsp;CUA&nbsp;skills"
        else:
            categories_label = f"{len(groups)} categories"
            apps_label = f"{app_count} apps · {skill_count:,}&nbsp;CUA&nbsp;skills"

        table = [
            "<table>",
            "  <thead><tr>",
            f'    <th align="left" width="22%" nowrap>{categories_label}</th>',
            f'    <th align="left">{apps_label}</th>',
            "  </tr></thead>",
        ]
        for category, labels in CATEGORIES.items():
            if category not in groups:
                continue
            # A separate body per category keeps GitHub's alternating row colors off.
            table.extend([
                "  <tbody><tr>",
                f'    <th scope="row" align="left">{escape(labels[lang])}</th>',
                "    <td>",
                *(f"      {card}" for card in groups[category]),
                "    </td>",
                "  </tr></tbody>",
            ])
        table.append("</table>")

        content = "\n\n".join([before + start, "\n".join(table), end + after])
        if write_if_changed(path, content, check_only):
            changed.append(path)
    return changed


def generate_per_app_indices(
    apps: list[dict[str, Any]], skills: list[dict[str, Any]], check_only: bool
) -> list[Path]:
    changed: list[Path] = []
    skills_by_app_lang: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for skill in skills:
        skills_by_app_lang[(skill["app"], skill["lang"])].append(skill)

    for app in apps:
        app_dir = SKILLS_DIR / app["category"] / app["id"]
        lines = [
            f"# {app['name']} — Skills Index",
            "",
        ]
        desc_en = app["description"].get("en", "")
        desc_zh = app["description"].get("zh-CN", "")
        if desc_en:
            lines.append(desc_en)
        if desc_zh and desc_zh != desc_en:
            lines.append("")
            lines.append(desc_zh)
        lines.extend(
            [
                "",
                f"- **Category**: `{app['category']}`",
                f"- **Languages**: {', '.join(f'`{l}`' for l in app['languages'])}",
                f"- **Skills**: {app['uniqueSkillCount']}",
                "",
            ]
        )

        app_sections = app.get("sections", [])
        for lang in app["languages"]:
            lang_label = LANG_LABELS.get(lang, lang)
            lang_skills = sorted(skills_by_app_lang[(app["id"], lang)], key=lambda s: s["slug"])
            by_slug = {s["slug"]: s for s in lang_skills}
            lines.append(f"## {lang_label} (`{lang}`)")
            lines.append("")
            lines.append(f"Direct index: [`./{lang}/INDEX.md`](./{lang}/INDEX.md)")
            lines.append("")
            if app_sections:
                for sec in app_sections:
                    sec_skills = [by_slug[slug] for slug in sec["skills"] if slug in by_slug]
                    if not sec_skills:
                        continue
                    sec_title = sec["title"].get(lang) or sec["title"].get("en", sec["id"])
                    lines.append(f"### {sec_title}")
                    lines.append("")
                    for s in sec_skills:
                        tags_str = ", ".join(f"`{t}`" for t in s["tags"][:5])
                        lines.append(f"- **[{s['title']}](./{lang}/{s['slug']}/SKILL.md)** — {s['description']} {tags_str}")
                    lines.append("")
            else:
                for s in lang_skills:
                    tags_str = ", ".join(f"`{t}`" for t in s["tags"][:5])
                    lines.append(f"- **[{s['title']}](./{lang}/{s['slug']}/SKILL.md)** — {s['description']} {tags_str}")
                lines.append("")

            # Per-app, per-language INDEX.md
            lang_title = (
                f"# {app['name']} 技能索引（{lang_label}）"
                if lang.startswith("zh")
                else f"# {app['name']} Skills Index ({lang_label})"
            )
            lang_desc = app["description"].get(lang) or desc_en
            lang_lines = [lang_title, ""]
            if lang_desc:
                lang_lines.extend([lang_desc, ""])
            if app_sections:
                for sec in app_sections:
                    sec_skills = [by_slug[slug] for slug in sec["skills"] if slug in by_slug]
                    if not sec_skills:
                        continue
                    sec_title = sec["title"].get(lang) or sec["title"].get("en", sec["id"])
                    lang_lines.append(f"## {sec_title}")
                    lang_lines.append("")
                    for s in sec_skills:
                        tags_str = " · ".join(f"`{t}`" for t in s["tags"][:6])
                        lang_lines.append(f"- **[{s['title']}](./{s['slug']}/SKILL.md)**")
                        lang_lines.append(f"  - {s['description']}")
                        if tags_str:
                            lang_lines.append(f"  - {tags_str}")
                    lang_lines.append("")
            else:
                for s in lang_skills:
                    tags_str = " · ".join(f"`{t}`" for t in s["tags"][:6])
                    lang_lines.append(f"- **[{s['title']}](./{s['slug']}/SKILL.md)**")
                    lang_lines.append(f"  - {s['description']}")
                    if tags_str:
                        lang_lines.append(f"  - {tags_str}")
                lang_lines.append("")

            lang_index_path = app_dir / lang / "INDEX.md"
            if write_if_changed(lang_index_path, "\n".join(lang_lines), check_only):
                changed.append(lang_index_path)

        app_index_path = app_dir / "INDEX.md"
        if write_if_changed(app_index_path, "\n".join(lines), check_only):
            changed.append(app_index_path)

    return changed


def generate_global_indices(
    apps: list[dict[str, Any]], skills: list[dict[str, Any]], check_only: bool
) -> list[Path]:
    changed: list[Path] = []
    all_langs = sorted({s["lang"] for s in skills})

    apps_by_id = {a["id"]: a for a in apps}
    for lang in all_langs:
        lang_skills = [s for s in skills if s["lang"] == lang]
        by_cat_app: dict[str, dict[str, list[dict[str, Any]]]] = defaultdict(lambda: defaultdict(list))
        for s in lang_skills:
            by_cat_app[s["category"]][s["app"]].append(s)

        is_zh = lang.startswith("zh")
        header = (
            f"# Skydive Skills 索引（{LANG_LABELS.get(lang, lang)}）"
            if is_zh
            else f"# Skydive Skills Index ({LANG_LABELS.get(lang, lang)})"
        )
        subtitle = (
            "面向 OpenAI Skydive 与 GUI Agent 的专业软件操作教程参考索引。按软件分类与软件名称组织。"
            if is_zh
            else "Curated GUI software tutorial index for OpenAI Skydive and computer-use agents, organized by category and application."
        )
        lines = [header, "", subtitle, ""]

        for cat_id in CATEGORIES:
            if cat_id not in by_cat_app:
                continue
            cat_name = CATEGORIES[cat_id].get(lang, CATEGORIES[cat_id]["en"])
            lines.append(f"## {cat_name} (`{cat_id}`)")
            lines.append("")
            for app_id in sorted(by_cat_app[cat_id]):
                app = apps_by_id[app_id]
                app_index = f"./skills/{cat_id}/{app_id}/{lang}/INDEX.md"
                lines.append(f"### [{app['name']}]({app_index})")
                lines.append("")
                for s in sorted(by_cat_app[cat_id][app_id], key=lambda item: item["slug"]):
                    lines.append(f"- **[{s['title']}](./{s['path']})** — {s['description']}")
                lines.append("")

        out_path = ROOT / f"INDEX.{lang}.md"
        if write_if_changed(out_path, "\n".join(lines), check_only):
            changed.append(out_path)

    # Compact llms.txt entrypoint (maps to per-app indices, lightweight JSON APIs, and llms-full.txt)
    llms_lines = [
        "# Skydive Skills",
        "",
        "> Curated, atomic, self-contained GUI reference guides for professional desktop applications, built for OpenAI Skydive and computer-use agents.",
        "",
        f"- Web Search & Reader: {SITE_BASE_URL}/",
        f"- Compact App Registry JSON: {SITE_BASE_URL}/api/apps.json",
        f"- Full Skill Listing (`llms-full.txt`): {SITE_BASE_URL}/llms-full.txt",
        f"- Full Machine Catalog JSON: {SITE_BASE_URL}/catalog.json",
        f"- Raw Catalog JSON: {RAW_BASE_URL}/catalog.json",
        "",
        "## Language Indices",
        "",
    ]
    for lang in all_langs:
        label = LANG_LABELS.get(lang, lang)
        llms_lines.append(f"- [{label} Index (`{lang}`)]({RAW_BASE_URL}/INDEX.{lang}.md)")
    llms_lines.extend(["", "## Applications", ""])
    for app in sorted(apps, key=lambda a: (a["category"], a["id"])):
        langs_str = ", ".join(app["languages"])
        desc = app["description"].get("en", "")
        lang_links = " · ".join(
            f"[`{l}` index]({RAW_BASE_URL}/skills/{app['category']}/{app['id']}/{l}/INDEX.md) "
            f"([json]({SITE_BASE_URL}/api/apps/{app['id']}.{l}.json), "
            f"[zip]({SITE_BASE_URL}/downloads/agent-skills/{app['id']}-{l}.zip))"
            for l in app["languages"]
        )
        llms_lines.append(
            f"- **[{app['name']}]({RAW_BASE_URL}/{app['indexPath']})** (`{app['category']}`; langs: {langs_str}; {app['uniqueSkillCount']} skills): {desc} — {lang_links}"
        )
    llms_lines.append("")

    llms_path = ROOT / "llms.txt"
    if write_if_changed(llms_path, "\n".join(llms_lines), check_only):
        changed.append(llms_path)

    # catalog.json
    catalog = {
        "schemaVersion": 1,
        "repo": f"{REPO_OWNER}/{REPO_NAME}",
        "siteBaseUrl": SITE_BASE_URL,
        "rawBaseUrl": RAW_BASE_URL,
        "categories": [
            {"id": cid, "labels": labels}
            for cid, labels in CATEGORIES.items()
            if any(a["category"] == cid for a in apps)
        ],
        "languages": [
            {"id": lang, "label": LANG_LABELS.get(lang, lang)} for lang in all_langs
        ],
        "apps": apps,
        "skills": skills,
    }
    catalog_text = json.dumps(catalog, ensure_ascii=False, indent=2) + "\n"
    catalog_path = ROOT / "catalog.json"
    if write_if_changed(catalog_path, catalog_text, check_only):
        changed.append(catalog_path)

    return changed


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate and index skydive-skills.")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Validate without writing files; fail if generated indices are out of date.",
    )
    parser.add_argument(
        "--no-strict-parity",
        action="store_true",
        help="Allow multilingual apps to have temporarily mismatched skill sets.",
    )
    args = parser.parse_args()

    apps, skills, errors = collect_data(strict_parity=not args.no_strict_parity)
    if errors:
        print("Validation errors found:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    changed = []
    changed.extend(update_readme_directories(apps, check_only=args.check))
    changed.extend(generate_per_app_indices(apps, skills, check_only=args.check))
    changed.extend(generate_global_indices(apps, skills, check_only=args.check))

    if args.check and changed:
        print("Generated index files are out of date. Run `python3 scripts/build_index.py`:", file=sys.stderr)
        for path in changed:
            print(f"  - {path.relative_to(ROOT)}", file=sys.stderr)
        return 1

    print(f"Indexed {len(apps)} apps and {len(skills)} skills ({len(changed)} files updated).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
