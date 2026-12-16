#!/usr/bin/env python3
"""Render the catalog and publish the raw references alongside their readers."""

import json
import re
import shutil
from collections import defaultdict
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined
from markdown_it import MarkdownIt

from build_index import ROOT, parse_frontmatter

SITE = ROOT / "site"
DIST = ROOT / "dist"
TEMPLATES = Environment(
    loader=FileSystemLoader(SITE), autoescape=True, undefined=StrictUndefined,
    trim_blocks=True, lstrip_blocks=True,
)
MARKDOWN = MarkdownIt("commonmark", {"html": False}).enable("table")
SHORTCUT = re.compile(r"(?:Cmd|Ctrl|Shift|Alt|Option)(?:[+-]\w+)*")
FEATURES = {
    ("photoshop", "teal-orange-grading"): "teal-orange-grading.webp",
    ("photoshop", "frequency-separation"): "frequency-separation.svg",
    ("photoshop", "japanese-airy-tone"): "japanese-airy-tone.webp",
}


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


def main():
    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    apps = {app["id"]: app for app in catalog["apps"]}
    if len(apps) != len(catalog["apps"]):
        raise ValueError("App IDs must be unique across categories for apps/<id>/")
    topics = defaultdict(dict)
    for skill in catalog["skills"]:
        topics[skill["app"], skill["slug"]][skill["lang"]] = skill

    TEMPLATES.globals.update(
        catalog=catalog, apps=apps,
        categories={c["id"]: c["labels"] for c in catalog["categories"]},
        languages={lang["id"]: lang["label"] for lang in catalog["languages"]},
        platforms={"macos": "macOS", "windows": "Windows", "linux": "Linux"},
    )
    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(SITE / "static", DIST / "static")
    (DIST / ".nojekyll").touch()
    indices = [f"INDEX.{lang['id']}.md" for lang in catalog["languages"]]
    for filename in ["llms.txt", "catalog.json", *indices]:
        shutil.copyfile(ROOT / filename, DIST / filename)

    featured = [(topics[key], cover) for key, cover in FEATURES.items() if key in topics]
    publish("", "home.html", topics=topics.values(), featured=featured)
    for app_id, app in apps.items():
        directory = Path(app["indexPath"]).parent
        (DIST / directory).mkdir(parents=True)
        for filename in ["icon.svg", "app.json", "INDEX.md",
                         *(f"{lang}/INDEX.md" for lang in app["languages"])]:
            dest = DIST / directory / filename
            dest.parent.mkdir(exist_ok=True)
            shutil.copyfile(ROOT / directory / filename, dest)

        groups = [group for (owner, _), group in topics.items() if owner == app_id]
        publish(f"apps/{app_id}/", "app.html", app=app, topics=groups)
        for group in groups:
            for lang, skill in group.items():
                source = ROOT / skill["path"]
                _, body = parse_frontmatter(source.read_text(encoding="utf-8"), source)
                more = [g[lang] for g in groups if g != group and lang in g]
                publish(skill["webPath"], "reader.html", app=app, skill=skill,
                        siblings=group, lang=lang, article=render_article(body), more=more[:3])
                shutil.copyfile(source, DIST / skill["path"])
                assets = source.parent / "assets"
                if assets.is_dir():
                    shutil.copytree(assets, DIST / skill["webPath"] / "assets")

    print(f"Built home, {len(apps)} app pages and {len(catalog['skills'])} readers in dist/")


if __name__ == "__main__":
    main()
