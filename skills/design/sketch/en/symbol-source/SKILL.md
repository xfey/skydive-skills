---
name: sketch-symbol-source
title: "Symbol sources, instances and detach scope"
description: "Edit one source, nest linked instances and choose which links survive detaching."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Symbols", "Master", "Source", "Instance", "Detach from Symbol"]
sources:
  - title: "Components"
    url: "https://www.sketch.com/docs/components-and-styles/components/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# Symbol sources, instances and detach scope

**Layer → Component → Create Component…** (⌘Y) converts selected layers. Since Ghent 2026.4, Symbols are Components. The former Master is the source.

- Name it, choose a group and set **Page** for the source. Top-level frames omit the Page choice. Press **C** or **Y** to insert another instance.

- Select an instance and press **⌘Return** for **Layer → Edit**. Source changes flow to linked instances. Click **Return to Instance** to jump back.

![Two instances share a source until one is detached](./assets/symbol-source.svg)

- Nest an instance inside another source. A source cannot contain its own instance. **⌘**-click to reach the nested layer and **⇧Esc** to select its containing component.

- On an instance use **Layer → Component → Detach** (⇧⌘Y, formerly Detach from Symbol) to break only the outer link. **Detach All Contents** (⌥⇧⌘Y) breaks nested links too.

- On the source, **Detach** converts the source and its instances back to regular containers. Select an instance for a single local exception.
