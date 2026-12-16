---
name: figma-screen-reader
title: "Prototype accessibility and screen reader order"
description: "Map layer names and actions to accessible roles and control the order of keyboard navigation."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [accessibility, screen reader, reading order, prototype]
sources:
  - title: "Accessible prototypes in Figma"
    url: "https://help.figma.com/hc/en-us/articles/7810391964695-Accessible-prototypes-in-Figma"
  - title: "Prototype actions"
    url: "https://help.figma.com/hc/en-us/articles/360040035874-Prototype-actions"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Prototype accessibility and screen reader order

Use a desktop browser or desktop app with VoiceOver on macOS or NVDA or JAWS on Windows. Mobile prototypes lack this mode.

- Top-level frames, components and instances expose their layer names as section labels. Shapes with an image fill use the layer name as alternative text. Use Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Rename selection** to replace generic image names with a description of their content.

- In **Prototype** (**Shift+E**), **On click** with **Navigate to** or **Open link** exposes a link. Other click actions, including **Open overlay**, expose buttons.

- Enable the screen reader and launch **Present**. Press **Tab** to focus **Skip to content**, then **Enter** to activate accessibility mode.

![Image names become alternative text and click actions determine control roles](./assets/screen-reader.svg)

- Use **Tab** to follow interactive controls. For regular frames correct unexpected order by rearranging **Layers**. Auto Layout follows the row or column sequence.

- Replay the same path. Toggle **Options → Accessibility settings → Adapt content for screen readers** to leave the mode.
