---
name: zotero-annotation-templates
title: "HTML templates for annotations and note titles"
description: "Customize quotation layout, conditional comments and generated titles with Zotero’s three template preferences."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Config Editor", "noteTemplates", "highlight", "comment"]
sources:
  - title: "Zotero · Note Templates"
    url: "https://www.zotero.org/support/note_templates"
  - title: "Zotero · Hidden Preferences"
    url: "https://www.zotero.org/support/preferences/hidden_preferences"
  - title: "Zotero 8 · Default preferences"
    url: "https://github.com/zotero/zotero/blob/8.0/defaults/preferences/zotero.js"
---

# HTML templates for annotations and note titles

Open **Settings > Advanced > Config Editor** and search for `extensions.zotero.annotations.noteTemplates.`. Copy the current string before editing a value.

1. The `highlight` key defaults to `<p>{{highlight}} {{citation}} {{comment}}</p>`. Keep `{{citation}}` to carry a usable source into a word processor.

2. For a separate comment only when present use `<blockquote>{{highlight}}</blockquote><p>{{citation}}</p>{{if comment}}<p>{{comment}}</p>{{endif}}`.

![.title → Heading + date · .highlight → Quote + citation · .note → Citation + comment](./assets/annotation-templates.svg)

3. The `note` key formats sticky notes with `{{citation}}` and `{{comment}}`. The `title` key controls a generated note heading, for example `<h1>{{title}}<br/>({{date}})</h1>`.

4. Confirm the string and insert a fresh annotation to see the result. Existing note text stays as written. Reset the modified preference to recover its built-in template.
