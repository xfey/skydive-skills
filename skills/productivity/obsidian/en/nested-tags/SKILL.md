---
name: obsidian-nested-tags
title: "Nested tag trees and combined searches"
description: "Structure slash-separated tags, switch between flat and tree views and combine filters by clicking."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Tags view", "Show nested tags", "tag:"]
sources:
  - title: "Obsidian Help · Tags"
    url: "https://help.obsidian.md/tags"
  - title: "Obsidian Help · Tags view"
    url: "https://help.obsidian.md/plugins/tags"
  - title: "Obsidian Help · Search"
    url: "https://help.obsidian.md/plugins/search"
---

# Nested tag trees and combined searches

A parent tag search includes descendants. The slash supplies hierarchy even if the parent never appears on its own.

1. Type `#parent/child` in the body or enter `parent/child` in the `tags` list. Tags ignore case, exclude spaces and require at least one nonnumeric character.

2. Enable **Tags view** and **Search** under `Settings > Core plugins`. Run **Show tags** via `⌘P` (`Ctrl+P`). Toggle **Show nested tags** and use the arrows to expand branches.

![Tag scope from branch to leaf](./assets/nested-tags.svg)

3. Sort with **Tag name (A to Z)** or **Frequency (high to low)**. Counts show notes carrying the tag. Click a tag to start a `tag:` search.

4. Hold `⌘` (`Ctrl`) while clicking another tag to add or remove it from the query. Use `OR` between alternatives to accept either branch.
