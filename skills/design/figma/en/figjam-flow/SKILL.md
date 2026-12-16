---
name: figma-figjam-flow
title: "FigJam Mermaid import and connector routing"
description: "Convert Mermaid syntax into editable nodes and control connector bends, labels and endpoint snapping."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [FigJam, Mermaid, connectors, flowchart]
sources:
  - title: "Create diagrams and flows with connectors in FigJam"
    url: "https://help.figma.com/hc/en-us/articles/1500004414542-Create-diagrams-and-flows-with-connectors-in-FigJam"
  - title: "Organize your FigJam board with sections"
    url: "https://help.figma.com/hc/en-us/articles/4939765379351-Organize-your-FigJam-board-with-sections"
---

# FigJam Mermaid import and connector routing

FigJam converts pasted Mermaid.js syntax into editable shapes and connectors.

- Click the board and use **Cmd+V** (Windows **Ctrl+V**) to paste the syntax. **LR** arranges a flow from left to right. Braces define a decision node.

- `flowchart LR; A[Start] --> B{Condition}; B -->|Yes| C[End]; B -->|No| D[Action]; D --> C;`

- Press **X** or **Shift+L** for a bent connector, **L** for a straight one. Drag between shapes until each end snaps. Press **Esc** to leave the tool.

![A decision node branches to two paths that share an endpoint](./assets/figjam-flow.svg)

- Select a connector and use its toolbar text control to label a branch. Drag the label along the line to clear bends.

- Drag a blue endpoint to change its attachment side. Hold **Cmd** (Windows **Ctrl**) while moving it to bypass edge snapping. Enclose the flow with **Shift+S** to move it as a section.
