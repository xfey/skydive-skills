---
name: cinema-4d-stitch-bridge
title: "Stitch and Sew versus Bridge"
description: "Join border rows by collapsing pairs or keeping both rows and building connecting faces."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Stitch and Sew", "Bridge", "Border pairs", "Midpoint", "Bridge strip"]
sources:
  - title: "Cinema 4D 2026 · Stitch and Sew"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLSTITCHANDSEW.html"
  - title: "Cinema 4D 2026 · Bridge"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLBRIDGE.html"
  - title: "Cinema 4D 2026 · Keyboard Shortcuts"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/Shortcuts.html"
---

# Stitch and Sew versus Bridge

Join border rows by collapsing pairs or keeping both rows and building connecting faces.

- On one editable object select two open rows with matching point counts. Use **M~P** for Stitch and Sew. Drag from one point or edge to its intended partner.

- With no modifier the first row moves to the second. Reverse the drag to keep the opposite side fixed. **⌘+Drag** (Windows **Ctrl+Drag**) welds at the midpoint.

![Border pairs (M~P) · Midpoint (⌘ · Ctrl) · Bridge strip (⇧ + Drag)](./assets/controls.svg)

- **⇧+Drag** creates faces across the gap while retaining the borders. On closed loops, start at corresponding vertices to avoid a spiral offset.

- For local control press **B** or **M~B** for Bridge. Drag between individual border edges to build a quad. Split an irregular opening into smaller regions before filling.
