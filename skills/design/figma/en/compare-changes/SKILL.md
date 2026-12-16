---
name: figma-compare-changes
title: "Dev Mode version comparison and code differences"
description: "Inspect added, edited and deleted layers with Compare changes, Overlay and Compare code."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Compare changes, Dev Mode, overlay, version history]
sources:
  - title: "Compare changes in Dev Mode"
    url: "https://help.figma.com/hc/en-us/articles/15023193382935-Compare-changes-in-Dev-Mode"
  - title: "Dev Mode statuses and notifications"
    url: "https://help.figma.com/hc/en-us/articles/26781702258583-Dev-Mode-statuses-and-notifications"
  - title: "Dev Mode focus view"
    url: "https://help.figma.com/hc/en-us/articles/23919923330455-Dev-Mode-focus-view"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Dev Mode version comparison and code differences

Use Dev Mode on a supported paid plan. Select a top-level frame for a timeline of versions.

- Press **Shift+D**, select a top-level frame and choose **Inspect → Compare changes**. Pick an earlier version in **Version history**. To compare two components directly, **Shift**-click both. In Design, Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Show version history** opens the full file timeline.

- In **Layers** distinguish **Added**, **Deleted** and **Edited**. Click an edited row to zoom both views to that layer.

- Start with **Side by side** for structural edits. Switch to **Overlay** and slide the current frame’s opacity near **50%** to reveal small offsets.

![Overlaid edges expose an 8 px change that the CSS comparison confirms](./assets/compare-changes.svg)

- **Compare code** shows differences for a selected edited layer. Choose the language and units before comparing values such as CSS **gap** and **padding**.

- On plans with the **Changed** state, the designer can click **Ready for dev**, add a reason and click **Done with changes**. Linked variable value changes alone may leave the status unchanged.
