---
name: obsidian-graph-filters
title: "Global and local graphs, depth and color groups"
description: "Restrict graph nodes with queries, trace link direction and prioritize overlapping color rules."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Graph view", "Local graph", "Depth", "Groups"]
sources:
  - title: "Obsidian Help · Graph view"
    url: "https://help.obsidian.md/plugins/graph"
  - title: "Obsidian Help · Search"
    url: "https://help.obsidian.md/plugins/search"
  - title: "Obsidian Help · Tabs"
    url: "https://help.obsidian.md/tabs"
---

# Global and local graphs, depth and color groups

The global graph spans the vault. A local graph starts at one note and expands by link distance.

1. Enable `Settings > Core plugins > Graph view`. Run **Open graph view** with `⌘G` (`Ctrl+G`) for the vault or `⌘P` (`Ctrl+P`) and **Open local graph** for the active note.

2. In local **Filters**, **Depth** 1 includes direct neighbors and 2 reaches their neighbors. Set **Incoming links**, **Outgoing links** and **Neighbor links** independently.

![Link distance and query-based coloring](./assets/graph-filters.svg)

3. In **Search files...**, use `-path:"archive/"` to omit a path. Toggle **Tags**, **Attachments**, **Existing files only** and **Orphans** to control extra nodes.

4. Use `Groups > New group`, enter a search such as `tag:#parent` and click the color circle. Drag rules to reorder them. Put a specific rule above a broader match.
