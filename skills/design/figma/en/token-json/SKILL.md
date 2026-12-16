---
name: figma-token-json
title: "Tokens Studio variable import and JSON view"
description: "Map Figma collections and modes to plugin token sets and extract their JSON with aliases intact."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Tokens Studio, design tokens, JSON, variables]
sources:
  - title: "Import Variables from Figma | Tokens Studio for Figma"
    url: "https://docs.tokens.studio/figma/import/variables/"
  - title: "JSON View | Tokens Studio for Figma"
    url: "https://docs.tokens.studio/manage-tokens/token-sets/json-view"
  - title: "Create and manage variables and collections"
    url: "https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections"
---

# Tokens Studio variable import and JSON view

Work in the file that owns the variables. The plugin builds a token set for each mode in each collection.

- In Quick Actions **Cmd+K** (Windows **Ctrl+K**) find **Tokens Studio for Figma** under Plugins. For a file with no plugin data choose **New empty file**.

- Open **Tokens → Styles & Variables → Import Variables**. Leave **Convert numbers to dimensions** off for unitless counts. For a size-only file enable it and leave **Use rem for dimension values** off for pixels.

- **Import** previews changes. **Create all** imports only **New Tokens**. **Update all** in **Existing Tokens** changes linked values without creating new tokens.

![One collection becomes two token sets and two JSON files](./assets/token-json.svg)

- Select a token set and switch **Token View → JSON**. Click inside the editor and use **Cmd+A** (Windows **Ctrl+A**) followed by **Cmd+C** (Windows **Ctrl+C**).

- Save each set as a separate JSON file. Include referenced base sets so a consuming tool can resolve aliases.
