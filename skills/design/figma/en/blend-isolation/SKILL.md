---
name: figma-blend-isolation
title: "Blend modes and group isolation"
description: "Choose the compositing scope for layers, individual paints and effects through the parent blend mode."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [blend modes, Multiply, Pass through, isolation]
sources:
  - title: "Apply blend modes to layers, fills, and effects"
    url: "https://help.figma.com/hc/en-us/articles/360040667874-Apply-blend-modes-to-layers-fills-and-effects"
  - title: "Update fills using the color picker"
    url: "https://help.figma.com/hc/en-us/articles/360041003774-Update-fills-using-the-color-picker"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Blend modes and group isolation

A layer’s blend mode determines how it mixes with visible pixels below. The parent determines where that mixing stops.

- **Appearance → Apply blend mode** affects the whole layer. **Multiply** darkens against underlying pixels and **Screen** lightens them.

- For one paint, open its **Fill** or **Stroke** swatch and click **Apply blend mode**. For an effect, use the blend control inside its own settings.

- Select the interacting layers and group with **Cmd+G** (Windows **Ctrl+G**). With **Pass through**, child blends can reach layers below the group. Alternatively run **Group selection** from Quick Actions **Cmd+K** (Windows **Ctrl+K**).

![The same Multiply layer crosses the group boundary differently under Pass through and Normal](./assets/blend-isolation.svg)

- Set the parent to **Normal** to composite the group internally first. The group result then covers the backdrop according to its opacity.

- Isolation limits the blend to a group. Use a mask or **Clip content** on a frame to hide pixels outside a boundary.
