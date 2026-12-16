---
name: figma-focus-inspection
title: "Dev Mode focus view and interactive inspection"
description: "Preview frame dimensions and variable modes locally and trace resolved values in Inspect."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [focus view, Dev Mode, responsive inspection, variables]
sources:
  - title: "Dev Mode focus view"
    url: "https://help.figma.com/hc/en-us/articles/23919923330455-Dev-Mode-focus-view"
  - title: "Navigate designs in Dev Mode"
    url: "https://help.figma.com/hc/en-us/articles/15023152204951-Navigate-designs-in-Dev-Mode"
  - title: "Variables in Dev Mode"
    url: "https://help.figma.com/hc/en-us/articles/27882809912471-Variables-in-Dev-Mode"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Dev Mode focus view and interactive inspection

Focus view requires a Full or Dev seat on Organization, Enterprise, Government or K–12 Education. Interactive inspection changes are visible only to you.

- Press **Shift+D**. Hover over the frame and click **Open in focus view** by its status. From Design use the status menu **Show in focus view**. Editors can flag a frame for inspection in Design with Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Mark as ready for dev**.

- Use the width and height controls or drag the frame handles. Width changes reveal wrapping, minimum sizes and constraints without modifying the source.

- Use the mode dropdown to preview another variable mode at the same size. Holding one dimension constant separates mode effects from resizing.

![Width and mode changes stay local to focus view](./assets/focus-inspection.svg)

- Select a bound layer. Click its variable reference in **Inspect** to review the mode, resolved value and alias chain.

- Use the reset control to return to the authored size. Choose **Inspect on page** for the surrounding screens. Leaving focus view clears temporary changes.
