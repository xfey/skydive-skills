---
name: figma-truncate-titles
title: "Text truncation, Max lines and resizing"
description: "Combine Truncate text with constrained width and automatic height to control multiline overflow."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [truncation, max lines, ellipsis, Auto Layout]
sources:
  - title: "Explore text properties"
    url: "https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties"
  - title: "Adjust text dimensions and resizing"
    url: "https://help.figma.com/hc/en-us/articles/27378154668951-Adjust-text-dimensions-and-resizing"
---

# Text truncation, Max lines and resizing

**Truncate text** hides overflow while preserving the full string. **Max lines** caps line count while allowing shorter text to occupy less height.

- For wrapping text in a regular frame, give the layer a definite width and choose **Auto height**. **Auto width** lets the line grow horizontally.

- Inside Auto Layout, use **Fill container** width under a constrained parent and **Hug contents** height. Create the parent with **Shift+A** or Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Add auto layout**.

- Open **Typography → Type settings**. Enable **Truncate text** before setting **Max lines**. With fixed height, the box boundary controls truncation instead.

![A two-line limit allows a single line to collapse while capping longer strings](./assets/truncate-titles.svg)

- For uniform line height without extra paragraph spacing, the maximum block height is **Max lines × line height**. Two lines at 24 px occupy up to 48 px.

- Resize the parent with **V** to change wrapping. If the ellipsis never appears, check whether an intermediate frame is expanding to fit the text.
