---
name: figma-move-library-components
title: "Moving published components between libraries"
description: "Preserve instance connections with Move to this file and distinguish a move from publishing a copy."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [libraries, move components, dependencies, publish]
sources:
  - title: "Move published components"
    url: "https://help.figma.com/hc/en-us/articles/4404848314647-Move-published-components"
  - title: "Review and accept library updates"
    url: "https://help.figma.com/hc/en-us/articles/360039234193-Review-and-accept-library-updates"
  - title: "什么？！你还不会搭建Figma设计组件库？ | 人人都是产品经理"
    url: "https://www.woshipm.com/share/6044611.html"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Moving published components between libraries

A move requires publishing rights in both libraries. The destination’s publish options determine which main component existing instances follow.

- Locate the main set in the source. Publish any hidden dependencies that will move with it. Include the complete set and the nested main components you intend to relocate.

- Cut with **Cmd+X** (Windows **Ctrl+X**). In the destination file clear the selection and paste with **Cmd+V** (Windows **Ctrl+V**). Copying would create independent assets.

- Before changing the variants, open **Libraries → This file → Publish** in the destination. Set each incoming component to **Move to this file**.

![One published set moves while consumer instances keep their connection](./assets/move-library-components.svg)

- **Publish as a copy** gives the pasted set a new identity. Check the move choices and click **Publish**. Undo and version restore cannot reverse a published move.

- In a consuming file, open **Libraries → Updates** and accept the moved assets. Use **Go to main component** on an instance to open the destination library. To check other links on this page, run Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Select all with same instance**.
