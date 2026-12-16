---
name: figma-batch-edit-variants
title: "Batch renaming and Multi-edit variants"
description: "Normalize layer paths, edit matching layers across variants and number independent selections."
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

# Batch renaming and Multi-edit variants

**Rename selection** changes names in the selection. **Multi-edit variants** uses those names and the nesting structure to find corresponding layers.

- Expand the component set in **Layers**. Hold **Cmd** (Windows **Ctrl**) to select the corresponding children without selecting their variant roots.

- Open **Rename selection** with **Cmd+R** (Windows **Ctrl+R**) or Quick Actions **Cmd+K** (Windows **Ctrl+K**). Enter one shared name in **Rename to**, check **Preview**, then click **Rename**.

![Matching child names under the same parent produce a common path](./assets/paths.svg)

- **Multi-edit variants** — Select one child and press **Q**. If a match is missing, compare each ancestor name and the child’s depth within the variants.

- Edit shared fields such as **W** and **H** once. Press **Q** again before editing a single variant. **Enter** on selected text layers edits their content together.

- **Number ↑ / Number ↓** inserts a sequence in **Rename to**. Set **Start ascending from** and check the preview order. Keep corresponding child names identical.

![Shared property changes and independent numbering have different selection scopes](./assets/scope.svg)
