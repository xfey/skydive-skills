---
name: obsidian-bases-cards
title: "Cards, image fitting and list layouts in Bases"
description: "Configure cover sources and cropping, change grid density and use a compact list for the same files."
app: obsidian
app_name: "Obsidian"
app_version: "1.9+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Bases", "Cards", "Image property", "Image fit"]
sources:
  - title: "Obsidian Help · Cards view"
    url: "https://help.obsidian.md/bases/views/cards"
  - title: "Obsidian Help · List view"
    url: "https://help.obsidian.md/bases/views/list"
  - title: "Obsidian Help · Views"
    url: "https://help.obsidian.md/bases/views"
---

# Cards, image fitting and list layouts in Bases

Cards display files as tiles. A second view can keep the same source files with a different presentation.

1. Enable `Settings > Core plugins > Bases`. Open a base, click the view name and **Add view**. Right-click the view name to set `Layout > Cards`.

2. Set **Card size** for width and **Image property** for the cover source. Use a quoted attachment link such as `"[[image.jpg]]"`, an image URL or a hex color.

![Fitting a wide image into a square card](./assets/bases-cards.svg)

3. Under **Image fit**, **Cover** fills the frame and crops overflow. **Contain** keeps all edges. **Image aspect ratio** starts at 1∶1 and controls frame height.

4. From 1.10, create a **List** layout. Set **Markers** for bullets or numbering, then use **Indent properties** and **Property separator** to arrange secondary fields.
