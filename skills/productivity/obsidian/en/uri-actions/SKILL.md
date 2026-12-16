---
name: obsidian-uri-actions
title: "Obsidian URI actions and encoded paths"
description: "Copy a deep link, address a vault by name or ID and encode parameters for navigation, searches and note creation."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["obsidian://", "Copy Obsidian URL for current file", "URI"]
sources:
  - title: "Obsidian Help · Obsidian URI"
    url: "https://help.obsidian.md/uri"
  - title: "Obsidian Help · More options menu"
    url: "https://help.obsidian.md/more-options-menu"
  - title: "Obsidian Help · Search"
    url: "https://help.obsidian.md/plugins/search"
---

# Obsidian URI actions and encoded paths

An `obsidian://` address sends an action to the desktop app. The part before `?` chooses the action, and `&` separates parameters.

1. Run **Copy Obsidian URL for current file** via `⌘P` (`Ctrl+P`) or select `More options > Copy path > as Obsidian URL`. Paste the resulting URL in an app that opens custom links.

2. In `obsidian://open?vault=V&file=A%2FB` replace `V` with the vault name or ID. `file` starts at the vault root and may omit `.md`. An absolute `path` overrides both fields.

![Encode values inside a URI](./assets/uri-actions.svg)

3. Encode each value separately. Spaces become `%20`, slashes `%2F` and literal hashes `%23`. With the Search core plugin enabled, `obsidian://search?vault=V&query=tag%3A%23a` runs `tag:#a`.

4. Use `obsidian://new?vault=V&file=A&content=x&append=true` to add content to A. `obsidian://daily?vault=V` opens or creates today’s note with **Daily notes** enabled in `Settings > Core plugins`.
