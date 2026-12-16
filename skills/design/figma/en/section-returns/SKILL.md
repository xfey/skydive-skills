---
name: figma-section-returns
title: "Section navigation and scroll state in prototypes"
description: "Target a section to resume its last visited frame and control scroll restoration separately."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [sections, prototype navigation, preserve scroll, state]
sources:
  - title: "Use sections in prototyping"
    url: "https://help.figma.com/hc/en-us/articles/16194160540567-Use-sections-in-prototyping"
  - title: "Organize your canvas with sections"
    url: "https://help.figma.com/hc/en-us/articles/9771500257687-Organize-your-canvas-with-sections"
  - title: "Preserve scroll position in prototypes"
    url: "https://help.figma.com/hc/en-us/articles/360051747774-Preserve-scroll-position-in-prototypes"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Section navigation and scroll state in prototypes

A **Section** remembers the last visited frame within its boundary. Scroll position is stored on the frame or scrollable layer.

- Press **Shift+S** and draw a section around related top-level frames. Drag a section over existing frames to include them.

- In **Prototype** (**Shift+E**), drag a connector to the section boundary. Choose **Navigate to** and confirm that the destination names the section.

- A direct frame destination always selects that frame. A section destination resumes its last visited frame. **Back** follows navigation history, which can include intermediate screens.

![A connection to the section resolves to its last active frame](./assets/section-returns.svg)

- To share scroll state across top-level frames, use identical names or a common prefix followed by **/**. Nested scroll layers need matching names and parent paths. Use Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Rename selection** to apply a shared prefix to the top-level names.

- **Interaction → State → Reset scroll position** overrides stored scroll positions for that navigation. Leave it unchecked to preserve them.
