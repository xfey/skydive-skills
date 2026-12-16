---
name: rhino-block-definitions
title: "Block definitions, instances and external links"
description: "Control shared edits and decide where an inserted definition stores its geometry."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["Block", "Insert", "BlockManager", "BlockEdit", "CreateUniqueBlock", "Embedded", "Linked"]
sources:
  - title: "McNeel · Rhino 8 · Block"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/block.htm"
  - title: "McNeel · Rhino 8 · Insert"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/insert.htm"
---

# Block definitions, instances and external links

A definition stores geometry and a base point. Each instance supplies its own placement, rotation and scale.

- Choose **Edit → Blocks → Create Block Definition** (`_Block`, ⌘+B, Windows Ctrl+B). Select objects, pick the base point and name the definition. Rhino replaces the originals with an instance.

- Use **Insert** (`_Insert`, ⌘+I, Windows Ctrl+I) for another instance or a file. Choose **Block instance** to retain shared edits. A group has independent member geometry.

![Block definitions, instances and external links · Embedded / Linked / Embedded and linked](./assets/controls.svg)

- **Embedded** stores a local definition. **Linked** reads the external file when loaded. **Embedded and linked** stores geometry with an update path. In **Block Definitions** (`_BlockManager`) use **Update** or browse to repair a missing link.

- Use **Edit Block in Place** (`_BlockEdit`) on a local instance and save to update every instance. Run `_CreateUniqueBlock` first to give a selection an independent definition.
