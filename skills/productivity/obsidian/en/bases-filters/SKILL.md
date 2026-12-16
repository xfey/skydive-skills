---
name: obsidian-bases-filters
title: "Bases filters and nested Boolean groups"
description: "Apply shared restrictions, narrow one view and switch between a visual builder and expressions."
app: obsidian
app_name: "Obsidian"
app_version: "1.9+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Bases", "Add filter group", "Advanced filter"]
sources:
  - title: "Obsidian Help · Views"
    url: "https://help.obsidian.md/bases/views"
  - title: "Obsidian Help · Bases syntax"
    url: "https://help.obsidian.md/bases/syntax"
  - title: "Obsidian Help · Functions"
    url: "https://help.obsidian.md/bases/functions"
---

# Bases filters and nested Boolean groups

An unfiltered base includes every vault file. Each view must satisfy both the shared filter and its own conditions.

1. Enable `Settings > Core plugins > Bases`. In a base open **Filter**, choose **All views** or **This view**, then **Add filter**.

2. Choose a property, comparison and value. The property type controls available operators. Restrict **file extension** to `md` to omit attachments.

![Intersecting global and local filters](./assets/bases-filters.svg)

3. Use **Add filter group** for nested rules. **All the following are true** requires every test, **Any of the following are true** accepts one or more, and **None of the following are true** excludes any match.

4. Click the code icon for **Advanced filter**. Use `file.ext == "md" && file.hasTag("a")`. Complex functions can prevent a return to **Simple filter** until simplified.
