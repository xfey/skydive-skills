---
name: capture-one-recipe-destinations
title: "Cross Recipe Tokens, subfolders and watermarks"
description: "Shared tokens provide reusable values. Each recipe still has its own folder root, naming pattern and watermark."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["Cross Recipe Tokens", "Recipe Name", "Job Name", "Watermark"]
sources:
  - title: "Cross Recipe Tokens tool"
    url: "https://support.captureone.com/hc/en-us/articles/4406101439633-Cross-Recipe-Tokens-tool"
  - title: "Tokens and their definitions"
    url: "https://support.captureone.com/hc/en-us/articles/360002578618-Tokens-and-their-definitions"
  - title: "Watermark tool"
    url: "https://support.captureone.com/hc/en-us/articles/360021063278-Watermark-tool"
---

# Cross Recipe Tokens, subfolders and watermarks

Shared tokens provide reusable values. Each recipe still has its own folder root, naming pattern and watermark.

1. In **Export > Cross Recipe Tokens**, enter **Subfolder** and **Job Name**. Highlight each recipe and set **Location > Folder** to the same root if outputs should stay together.

2. In **Location > Subfolder > …** insert **[Subfolder]/[Recipe Name]**. Type the slash between tokens for nested folders. Read **Sample** to distinguish the actual path from the filename.

![Folder (Output) · Subfolder (Job → recipe) · Naming (Job_IMG_01)](./assets/controls.svg)

3. Set **Naming > Format** to **[Job Name]_[Image Name]**. Add a counter when exporting several variants with the same source name into one directory.

4. Choose **Watermark > Kind > Text** for tokens or **Image** for a transparent graphic. Adjust Scale, Opacity and offsets. Set **None** in the clean recipe and preview each separately.
