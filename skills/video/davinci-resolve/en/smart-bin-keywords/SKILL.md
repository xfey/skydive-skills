---
name: davinci-resolve-smart-bin-keywords
title: "Smart Bin rules and keyword metadata"
description: "Batch-tag clips and build live filters with nested All and Any conditions."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Media Pool", "Keywords", "Smart Bins", "metadata"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 389–393, 409–412"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=389"
---

# Smart Bin rules and keyword metadata

Smart Bins display matching Media Pool items without moving them. A single clip can appear in multiple results as its metadata changes.

1. On Media (**Shift+2**), select clips and open `Metadata`. Type in `Keywords`, select a suggestion with the arrow keys and press **Return** (Windows **Enter**). Click `Save` after a batch edit.

2. Choose `Media Pool > … > Show Smart Bins`. Right-click blank space in the Smart Bins section → `Create Smart Bin`.

3. Choose the metadata category containing Keywords, set the operator to Contains and enter the tag. Use **+** for additional conditions.

![All, Any and nested keyword rules as Boolean expressions](./assets/diagram.svg)

4. `All` requires every test, `Any` requires at least one. **Option-click** (Windows **Alt-click**) **+** to nest an Any group inside All, such as one keyword plus either of two cameras.

5. Dropping clips onto automatic Keyword, Shot or Scene bins assigns that metadata. Dragging onto a custom rule bin cannot force membership.
