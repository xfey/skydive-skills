---
name: figma-sticky-anchors
title: "Sticky and Fixed positioning with Scroll to"
description: "Choose scroll behavior, control sticky stacking and reserve space above anchor targets."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [sticky, Scroll to, anchors, prototype]
sources:
  - title: "Prototype scroll and overflow behavior"
    url: "https://help.figma.com/hc/en-us/articles/360039818734-Prototype-scroll-and-overflow-behavior"
  - title: "Prototype actions"
    url: "https://help.figma.com/hc/en-us/articles/360040035874-Prototype-actions"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Sticky and Fixed positioning with Scroll to

Scroll settings belong to two levels. **Overflow** sets the viewport’s scroll axis. **Position** sets how each child responds.

- To create the viewport, run Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Frame selection** on the content, then reduce the frame height. Turn on **Clip content**. Press **Shift+E** and select **Scroll behavior → Overflow → Vertical**.

- **Scroll with parent** moves with the content. **Fixed** stays in place from the start. Inside Auto Layout, first take a fixed child out of flow with **Ignore auto layout**.

- **Sticky** scrolls until its top reaches the parent’s top. It leaves with its immediate parent. To keep it above content throughout the viewport, use a direct child and raise it in **Layers**.

![Top padding equal to the sticky height plus clearance keeps the target visible](./assets/sticky-anchors.svg)

- In **Interactions → + → On click → Scroll to**, choose a direct child of the scrollable frame. For a deeper target, drag the prototype connector to it. Choose **Instant** or **Animate**.

- Target a wrapper with top padding equal to the sticky height plus clearance. The scroll range ends at the content edge, so the final anchor may need extra trailing space.
