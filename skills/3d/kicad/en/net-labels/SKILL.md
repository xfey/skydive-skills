---
name: kicad-net-labels
title: "Local, global and hierarchical label scope"
description: "Choose which copies of a net name connect across sheets and repeated instances."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Schematic Editor", "Local Label", "Global Label", "Hierarchical Label", "Net Name"]
sources:
  - title: "KiCad 9.0 · Schematic Editor · Labels"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#labels"
  - title: "KiCad 9.0 · Schematic Editor · Adding and editing labels"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#adding_and_editing_labels"
  - title: "KiCad 9.0 · Schematic Editor · Label overview"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#hierarchical-labels"
---

# Local, global and hierarchical label scope

In the Schematic Editor use the **Place** menu. Click the label’s anchor onto the wire, then use **E** to edit text and shape.

- **L** places a local net label. Matching names connect within this sheet instance. Two instances of one file can each have an independent `OUT`.

- **⌘L** (**Ctrl+L** on Windows/Linux) places a global label. Matching global labels join across the entire hierarchy, including repeated sheets.

![Local scope · Global net · Parent pin](./assets/controls.svg)

- **H** places a hierarchical label. The interface runs through a matching pin on the parent sheet symbol. The parent wiring determines which instances join.

- **Inter-sheet references** link global labels across pages. For competing names the priority is global label, power symbol, local label, hierarchical label, then sheet pin. Enable them under **Schematic Setup → Formatting**.
