---
name: obsidian-canvas-connections
title: "Canvas connectors, labels and arrow direction"
description: "Connect card edges, redirect endpoints, set arrowheads and label relationships on a board."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Canvas", "Line direction", "Edit label", "Follow connection"]
sources:
  - title: "Obsidian Help · Canvas"
    url: "https://help.obsidian.md/plugins/canvas"
  - title: "Obsidian Help · Core plugins"
    url: "https://help.obsidian.md/plugins"
---

# Canvas connectors, labels and arrow direction

A Canvas connection has two endpoints and an optional label. Direction is independent of card position.

1. Enable `Settings > Core plugins > Canvas`. Open a `.canvas` file. Hover on a card edge and drag its filled circle to another card’s edge.

2. Select the connection and open **Line direction**. The initial arrow points toward the second card. Choose **Nondirectional**, **Unidirectional** or **Bidirectional**.

![Arrowheads on the same pair of cards](./assets/canvas-connections.svg)

3. Double-click the line and type a label. Press `Esc` or click outside to finish. **Set color** changes the selected connection’s color.

4. Hover over the line to expose endpoint handles. Drag one to another card to reroute or release it over empty space to disconnect.
