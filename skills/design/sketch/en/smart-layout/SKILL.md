---
name: sketch-smart-layout
title: "Legacy Smart Layout in Symbols"
description: "Set directional growth, preserve padding across overrides and repair stale instance sizes."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Smart Layout", "Symbols", "overrides", "minimum width"]
sources:
  - title: "Smart Layout (Legacy)"
    url: "https://www.sketch.com/docs/designing/smart-layout/"
  - title: "Components"
    url: "https://www.sketch.com/docs/components-and-styles/components/"
  - title: "Athens (2025.1)"
    url: "https://www.sketch.com/changelog/athens/"
---

# Legacy Smart Layout in Symbols

Open a Symbol instance’s source with **⌘Return**. Choose **Arrange → Smart Layout (legacy)** on the source, group or frame. Symbols became Components in 2026.4. Since Athens, ⌘L adds a stack.

- For horizontal growth choose **Left to Right**, **Right to Left** or **Center**. Give text automatic width so a longer override can push its neighbors.

- For vertical growth choose **Top to Bottom**, **Bottom to Top** or **Middle**. Use automatic text height so extra lines move following layers.

![Horizontal growth from the center and vertical growth from the top](./assets/smart-layout.svg)

- Group layers that need a second direction and apply Smart Layout to that group separately. Hiding a nested instance closes its gap in the parent.

- In **Inspector → Layout** set minimum width for horizontal components or minimum height for vertical ones. Leave it blank to shrink freely.

- Use **Pause Smart Layout** in the same Arrange submenu for independent edits. After source changes, select a stale instance and click **Size instance to fit content**.
