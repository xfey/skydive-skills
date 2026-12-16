---
name: obsidian-internal-links
title: "Wikilinks, Markdown links and path resolution"
description: "Choose generated link syntax and path depth, and distinguish a local display label from a reusable alias."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Use [[Wikilinks]]", "New link format", "Alias", "Automatically update internal links"]
sources:
  - title: "Obsidian Help · Internal links"
    url: "https://help.obsidian.md/links"
  - title: "Obsidian Help · Aliases"
    url: "https://help.obsidian.md/aliases"
  - title: "Obsidian Help · Settings"
    url: "https://help.obsidian.md/settings"
---

# Wikilinks, Markdown links and path resolution

Link generation has two controls under `Settings > Files and links`. One sets delimiters and the other chooses the target path.

1. Type `[[` and select a file. With **Use [[Wikilinks]]** enabled use `[[Note|Label]]`. Disable it to generate Markdown such as `[Label](Note.md)`. Encode spaces as `%20` in Markdown destinations.

2. In **New link format**, **Shortest path when possible** adds folders only as needed to disambiguate files with identical names.

![Three paths from A/Source.md to B/Note.md](./assets/internal-links.svg)

3. **Path from current file** uses the source folder and `../` to ascend. **Path from vault folder** starts at the vault root. Enable **Automatically update internal links** to adjust references on rename.

4. The text after `|` applies once. Add names to the target’s `aliases` list to suggest them vault-wide. Choosing an alias inserts the real target with that display text.
