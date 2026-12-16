---
name: figma-batch-edit-variants
title: "Batch rename and multi-edit matching variant layers"
description: "Normalize inconsistent child names, synchronize icon sizing with multi-edit, and number exported frames without breaking matches."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Rename layers, multi-edit variants, matching layers, batch rename, component maintenance]
sources:
  - title: "Rename Layers"
    url: "https://help.figma.com/hc/en-us/articles/360039958934-Rename-Layers"
  - title: "Edit objects on the canvas in bulk"
    url: "https://help.figma.com/hc/en-us/articles/21635177948567-Edit-objects-on-the-canvas-in-bulk"
  - title: "Select layers and objects"
    url: "https://help.figma.com/hc/en-us/articles/360040449873-Select-layers-and-objects"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
  - title: "Figma.Cool 中文社区译文｜使用快捷键与快捷操作"
    url: "https://www.figma.cool/official-docs/Use-shortcuts-and-quick-actions"
---

# Batch rename and multi-edit matching variant layers

A button set has three states. Each state contains a 16 px icon frame under **Content**, but the icon frames have different names. Normalize just that level.

1. Expand the three variants in `Layers`. Hold **Cmd** (Windows **Ctrl**) and click the icon frames **Plus**, **Glyph** and **Icon 2**. Keep the variant roots out of the selection.
2. Press **Cmd+R** (Windows **Ctrl+R**) or open Quick Actions **Cmd+K** (Windows **Ctrl+K**) and find `Rename selection`. Enter `Icon` in `Rename to`. Confirm three identical names in `Preview`, then click `Rename`.

![Three inconsistent child names become the same Content/Icon path](./assets/paths.svg)

3. Select one renamed frame. Press **Q** or click `Multi-edit variants` at the top of the right sidebar. If a match is missing, check that the frame sits directly inside **Content** in every state.
4. Set **W 20, H 20** together. Press **Q** to exit before adjusting the disabled state alone. Pressing **Enter** with multiple text layers selected would replace their copy together.
5. To number separate export frames, select those frames and reopen `Rename`. In `Rename to` enter `Preview-`, click `Number ↑`, set `Start ascending from` to **1** and check the order. Use `Number ↓` to reverse it. Keep matching children unnumbered.

![Multi-edit changes all icon frames while export numbering applies only to outer frames](./assets/scope.svg)
