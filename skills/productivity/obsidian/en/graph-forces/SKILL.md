---
name: obsidian-graph-forces
title: "Graph forces, label fading and link display"
description: "Tune graph spacing, distinguish directional edges and adjust label visibility at different zoom levels."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Forces", "Text fade threshold", "Repel force", "Link distance"]
sources:
  - title: "Obsidian Help · Graph view"
    url: "https://help.obsidian.md/plugins/graph"
  - title: "Obsidian Help · Bookmarks"
    url: "https://help.obsidian.md/plugins/bookmarks"
---

# Graph forces, label fading and link display

**Forces** governs node placement. **Display** changes how the resulting network is drawn.

1. Enable `Settings > Core plugins > Graph view`. Press `⌘G` (`Ctrl+G`), click the settings gear and expand **Forces**.

2. Raise **Center force** to pull outlying nodes inward. Increase **Repel force** to separate crowded nodes. Drag a node and release to let the layout settle.

![How forces change the same network](./assets/graph-forces.svg)

3. **Link force** strengthens attraction along existing edges. **Link distance** adjusts their preferred length. Neither creates a link in the source files.

4. Under **Display** adjust **Node size** and **Link thickness** separately. Toggle **Arrows**, zoom in for direction and tune **Text fade threshold** to change when names fade.
