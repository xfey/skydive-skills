---
name: cinema-4d-commander-hierarchy
title: "Commander and Object Manager insertion keys"
description: "Create a generator above the selection or fit a deformer beneath it without dragging rows."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Commander", "Object Manager", "Generator", "Deformer"]
sources:
  - title: "Cinema 4D 2026 · The Commander"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/Commander.html"
  - title: "Cinema 4D 2026 · Keyboard Shortcuts"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/Shortcuts.html"
  - title: "Cinema 4D 2026 · Deformer"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/5460.html"
---

# Commander and Object Manager insertion keys

Create a generator above the selection or fit a deformer beneath it without dragging rows.

- Press **⇧C** over the relevant manager. Commander ranks hits by context. Separate terms with spaces for AND, or use the vertical bar for OR. Choose with arrows and Return.

- Select a mesh in **Object Manager** (⇧F1). **⌥+Click** (Windows **Alt+Click**) on the Subdivision Surface palette icon wraps it in a parent. **Q** toggles the parent generator with its child selected.

![⌥ + Click (Alt + Click · Parent) · ⇧ + Click (Child) · ⌘ + Click (Ctrl + Click · Peer)](./assets/controls.svg)

- **⇧+Click** Bend to insert a child aligned to the selected object. Check the cage orientation since bending follows local axes.

- **⌘+Click** (Windows **Ctrl+Click**) creates a peer. Middle-click a row to select its branch. **⌥G** (Windows **Alt+G**) groups the selection under a Null.
