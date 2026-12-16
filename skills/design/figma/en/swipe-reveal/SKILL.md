---
name: figma-swipe-reveal
title: "Swipe to reveal a row action with Smart animate"
description: "Slide a message row over a stationary archive action using matched layers, clipping and On drag."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Smart animate, On drag, swipe, Clip content, micro-interactions]
sources:
  - title: "Smart animate layers between frames"
    url: "https://help.figma.com/hc/en-us/articles/360039818874-Smart-animate-layers-between-frames"
  - title: "Prototype triggers"
    url: "https://help.figma.com/hc/en-us/articles/360040035834-Prototype-triggers"
  - title: "Play your prototypes"
    url: "https://help.figma.com/hc/en-us/articles/360040318013-Play-your-prototypes"
---

# Swipe to reveal a row action with Smart animate

Use two screen frames for the closed and open positions. The archive action stays behind the moving surface throughout the transition.

1. Inside **Inbox**, make a regular **360 × 72** frame named **Row** and enable `Clip content`. Place a **72 × 72** Archive action at **X 288**. Above it put an opaque **360 × 72** frame named **Front** at **X 0** with the sender and subject inside. To wrap existing content, use Quick Actions **Cmd+K** (Windows **Ctrl+K**) → `Frame selection`.
2. Duplicate Inbox with **Cmd+D** (Windows **Ctrl+D**) and name the copy **Revealed**. In the copy set only `Row > Front` to **X −72**. Leave Archive at **X 288** and keep Front nested inside Row.

![Only Front travels left by the width of the Archive action](./assets/offset.svg)

3. In `Prototype`, drag the connection handle from the original **Front** to the **Revealed** screen. Set `On drag > Navigate to`, choose **Smart animate**, **Ease out**, **200 ms**. Connect the second Front back to Inbox with the same settings.
4. Click `Present`. Drag the row left to reveal Archive and right to close it. Drag distance controls progress. The easing and duration shape the finish after release.
5. If Front fades, hover over it in `Prototype`. The other Front should highlight. Restore matching names and nesting on both sides, including the **Row** parent. Keep Archive below Front in both layer stacks.

![Matching layer paths produce movement while a renamed parent breaks the match](./assets/matching.svg)
