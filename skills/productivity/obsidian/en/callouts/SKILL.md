---
name: obsidian-callouts
title: "Callout types, custom titles and nested folds"
description: "Control a callout’s icon, initial expansion and quotation depth from its first line."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Insert callout", "Callout type", "Tip", "Warning"]
sources:
  - title: "Obsidian Help · Callouts"
    url: "https://help.obsidian.md/callouts"
  - title: "Obsidian Help · Basic formatting syntax"
    url: "https://help.obsidian.md/syntax"
---

# Callout types, custom titles and nested folds

A callout starts with a quoted type marker. Keep each body line inside the same quotation.

1. Select text and run **Insert callout** from `⌘P` (`Ctrl+P`), or type `> [!tip] Title`. Omit the title for the type’s default heading.

2. Right-click the title in Live Preview to change the type. `note`, `info`, `tip`, `warning`, `danger` and `quote` select different icons and colors.

![The sign immediately after the bracket sets the initial state](./assets/callouts.svg)

3. Attach `+` or `-` directly after `]` to start expanded or collapsed. Click the arrow to toggle a foldable callout.

4. Nest with `> > [!info]` and prefix its body with `> >`. A line containing only `>` separates paragraphs inside the outer callout.
