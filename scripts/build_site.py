#!/usr/bin/env python3
"""Render the catalog and publish the raw references alongside their readers."""

import json
import re
import shutil
from collections import defaultdict
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined
from markdown_it import MarkdownIt

from build_index import PUBLIC_SITE_URL, RAW_BASE_URL, ROOT, SITE_BASE_URL, parse_frontmatter
from export_agent_skills import export_app_zips

SITE = ROOT / "site"
DIST = ROOT / "dist"
TEMPLATES = Environment(
    loader=FileSystemLoader(SITE), autoescape=True, undefined=StrictUndefined,
    trim_blocks=True, lstrip_blocks=True,
)
MARKDOWN = MarkdownIt("commonmark", {"html": False}).enable("table")
SHORTCUT = re.compile(r"(?:Cmd|Ctrl|Shift|Alt|Option)(?:[+-]\w+)*")


def render_article(body):
    """Keep Markdown list starts, and turn standalone images into captioned links."""
    tokens = MARKDOWN.parse(body)
    for i, token in enumerate(tokens):
        if token.type != "inline":
            continue
        parts = token.children
        if (len(parts) == 1 and parts[0].type == "image"
                and tokens[i - 1].type == "paragraph_open"):
            tokens[i - 1].tag = tokens[i + 1].tag = "figure"
            tokens[i - 1].hidden = tokens[i + 1].hidden = False
            image = parts[0]
            # markdown-it validates the image URL before it produces an image token.
            token.type = "html_block"
            token.content = TEMPLATES.get_template("figure.html").render(
                src=image.attrGet("src"), caption=image.content
            )
        for start, text, end in zip(parts, parts[1:], parts[2:]):
            if (start.type == "strong_open" and end.type == "strong_close"
                    and SHORTCUT.fullmatch(text.content)):
                start.tag = end.tag = "kbd"
    return MARKDOWN.renderer.render(tokens, MARKDOWN.options, {})


def publish(directory, template, **context):
    folder = DIST / directory
    folder.mkdir(exist_ok=True, parents=True)
    root = "../" * len(Path(directory).parts) or "./"
    page = TEMPLATES.get_template(template).render(root=root, **context)
    (folder / "index.html").write_text(page.lstrip(), encoding="utf-8")


def publish_machine_endpoints(catalog, apps):
    """Publish lightweight per-app JSON/JSONL catalogs, llms-full.txt, and agentskills.io ZIPs."""
    api_dir = DIST / "api"
    app_api_dir = api_dir / "apps"
    app_api_dir.mkdir(parents=True, exist_ok=True)

    skills_by_app_lang = defaultdict(list)
    for skill in catalog["skills"]:
        skills_by_app_lang[(skill["app"], skill["lang"])].append(skill)

    # Keep the home page small. Only download the fields needed to search and link.
    search_fields = ("app", "appName", "category", "title", "description", "webPath", "tags")
    for language in catalog["languages"]:
        code = language["id"]
        records = [
            {key: skill[key] for key in search_fields}
            for skill in catalog["skills"] if skill["lang"] == code
        ]
        (api_dir / f"search-{code}.json").write_text(
            json.dumps(records, ensure_ascii=False, separators=(",", ":")), encoding="utf-8"
        )

    registry_apps = []
    for app in sorted(apps.values(), key=lambda a: (a["category"], a["id"])):
        app_id = app["id"]
        endpoints = {}
        for lang in app["languages"]:
            lang_skills = sorted(skills_by_app_lang[(app_id, lang)], key=lambda s: s["slug"])
            payload = {
                "schemaVersion": catalog.get("schemaVersion", 1),
                "app": app,
                "lang": lang,
                "skillCount": len(lang_skills),
                "skills": lang_skills,
            }
            (app_api_dir / f"{app_id}.{lang}.json").write_text(
                json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
            )
            jsonl_lines = [json.dumps(s, ensure_ascii=False) for s in lang_skills]
            (app_api_dir / f"{app_id}.{lang}.jsonl").write_text(
                "\n".join(jsonl_lines) + ("\n" if jsonl_lines else ""), encoding="utf-8"
            )
            endpoints[lang] = {
                "indexUrl": f"{SITE_BASE_URL}/skills/{app['category']}/{app_id}/{lang}/INDEX.md",
                "rawIndexUrl": f"{RAW_BASE_URL}/skills/{app['category']}/{app_id}/{lang}/INDEX.md",
                "jsonUrl": f"{SITE_BASE_URL}/api/apps/{app_id}.{lang}.json",
                "jsonlUrl": f"{SITE_BASE_URL}/api/apps/{app_id}.{lang}.jsonl",
                "agentSkillsZipUrl": f"{SITE_BASE_URL}/downloads/agent-skills/{app_id}-{lang}.zip",
            }
        registry_apps.append({**app, "endpoints": endpoints})

    registry = {
        "schemaVersion": catalog.get("schemaVersion", 1),
        "repo": catalog.get("repo"),
        "siteBaseUrl": catalog.get("siteBaseUrl", SITE_BASE_URL),
        "rawBaseUrl": catalog.get("rawBaseUrl", RAW_BASE_URL),
        "categories": catalog["categories"],
        "languages": catalog["languages"],
        "appCount": len(registry_apps),
        "totalSkillCount": len(catalog["skills"]),
        "apps": registry_apps,
    }
    (api_dir / "apps.json").write_text(
        json.dumps(registry, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    # Full flat skill listing at /llms-full.txt (keeps /llms.txt compact)
    full_lines = [
        "# Skydive Skills — Full Skill Index",
        "",
        f"> Complete flat listing of all {len(catalog['skills'])} skills across {len(apps)} applications. For a compact map, read {SITE_BASE_URL}/llms.txt.",
        "",
    ]
    for s in sorted(
        catalog["skills"],
        key=lambda item: (item["category"], item["app"], item["lang"], item["slug"]),
    ):
        full_lines.append(f"- [{s['appName']} / {s['lang']} / {s['title']}]({s['rawUrl']}): {s['description']}")
    full_lines.append("")
    (DIST / "llms-full.txt").write_text("\n".join(full_lines), encoding="utf-8")

    # Strict agentskills.io per-app, per-language ZIP archives
    zips = export_app_zips(catalog, DIST / "downloads" / "agent-skills")
    return len(zips)


def main():
    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    apps = {app["id"]: app for app in catalog["apps"]}
    if len(apps) != len(catalog["apps"]):
        raise ValueError("App IDs must be unique across categories for apps/<id>/")
    topics = defaultdict(dict)
    for skill in catalog["skills"]:
        topics[skill["app"], skill["slug"]][skill["lang"]] = skill

    # Keep the Chinese labels compact on filters and app cards.
    categories = {c["id"]: c["labels"].copy() for c in catalog["categories"]}
    for key, label in {
        "design": "矢量与 UI", "video": "视频剪辑", "3d": "3D 建模",
        "audio": "音频制作", "office": "办公演示", "productivity": "效率笔记", "data": "数据分析",
        "system": "系统工具",
        "web": "网页云台",
        "games": "游戏",
    }.items():
        if key in categories:
            categories[key]["zh-CN"] = label

    TEMPLATES.globals.update(
        catalog=catalog, apps=apps,
        llms_url=f"{PUBLIC_SITE_URL}/llms.txt",
        categories=categories,
        languages={lang["id"]: lang["label"] for lang in catalog["languages"]},
        platforms={"macos": "macOS", "windows": "Windows", "linux": "Linux"},
    )
    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(SITE / "static", DIST / "static")
    shutil.copytree(ROOT / "assets" / "logo", DIST / "static" / "logo")
    (DIST / ".nojekyll").touch()
    indices = [f"INDEX.{lang['id']}.md" for lang in catalog["languages"]]
    for filename in ["llms.txt", "catalog.json", *indices]:
        shutil.copyfile(ROOT / filename, DIST / filename)

    # Keep the curated gallery order independent of API ordering. New apps follow.
    gallery = [
        "photoshop", "premiere-pro", "after-effects", "lightroom-classic",
        "illustrator", "qgis", "davinci-resolve", "final-cut-pro",
        "capcut", "obs-studio", "blender", "figma",
        "excel", "word", "powerpoint", "keynote",
        "logic-pro", "audacity", "obsidian", "notion",
    ]
    ordered = [apps[key] for key in gallery if key in apps]
    ordered.extend(app for key, app in apps.items() if key not in gallery)
    publish("", "home.html", gallery=ordered, reference_count=f"{len(topics):,}")
    for app_id, app in apps.items():
        directory = Path(app["indexPath"]).parent
        (DIST / directory).mkdir(parents=True)
        for filename in ["icon.svg", "app.json", "INDEX.md",
                         *(f"{lang}/INDEX.md" for lang in app["languages"])]:
            dest = DIST / directory / filename
            dest.parent.mkdir(exist_ok=True)
            shutil.copyfile(ROOT / directory / filename, dest)

        groups_by_slug = {
            slug: group for (owner, slug), group in topics.items() if owner == app_id
        }
        app_sections = []
        for sec in app.get("sections", []):
            sec_topics = [groups_by_slug[slug] for slug in sec["skills"] if slug in groups_by_slug]
            if sec_topics:
                app_sections.append(
                    {
                        "id": sec["id"],
                        "title": sec["title"],
                        "topics": sec_topics,
                    }
                )
        if app_sections:
            groups = [g for sec in app_sections for g in sec["topics"]]
        else:
            groups = list(groups_by_slug.values())

        publish(f"apps/{app_id}/", "app.html", app=app, topics=groups, sections=app_sections)
        for idx, group in enumerate(groups):
            rotated = groups[idx + 1:] + groups[:idx]
            for lang, skill in group.items():
                source = ROOT / skill["path"]
                _, body = parse_frontmatter(source.read_text(encoding="utf-8"), source)
                section_id = skill.get("section")
                if section_id:
                    same_section = [
                        g[lang] for g in rotated
                        if lang in g and g[lang].get("section") == section_id
                    ]
                    other_sections = [
                        g[lang] for g in rotated
                        if lang in g and g[lang].get("section") != section_id
                    ]
                    more = (same_section + other_sections)[:3]
                else:
                    more = [g[lang] for g in rotated if lang in g][:3]
                publish(skill["webPath"], "reader.html", app=app, skill=skill,
                        siblings=group, lang=lang, article=render_article(body), more=more)
                shutil.copyfile(source, DIST / skill["path"])
                assets = source.parent / "assets"
                if assets.is_dir():
                    shutil.copytree(assets, DIST / skill["webPath"] / "assets")

    zip_count = publish_machine_endpoints(catalog, apps)
    print(
        f"Built home, {len(apps)} app pages, {len(catalog['skills'])} readers, "
        f"per-app JSON/JSONL APIs, llms-full.txt and {zip_count} agentskills.io ZIPs in dist/"
    )


if __name__ == "__main__":
    main()
