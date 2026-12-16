---
name: figma-batch-edit-variants
title: "批量重命名与多重编辑组件变体"
description: "统一嵌套图层名称，用多重编辑同步各状态的图标尺寸，再单独给导出画框编号。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [批量重命名, 多重编辑, 匹配图层, 变体, 组件维护, Multi-edit]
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

# 批量重命名与多重编辑组件变体

同一按钮的三种状态都有一个 16 px 图标画框，位于 **Content** 下，但图层名各不相同。先把这一层的名称对齐。

1. 在 `Layers` 中展开三个变体。按住 **Cmd**（Windows **Ctrl**）依次点选 **Plus、Glyph、Icon 2** 三个图标画框，保留各自的变体根层名称。
2. 按 **Cmd+R**（Windows **Ctrl+R**），或按 **Cmd+K**（Windows **Ctrl+K**）打开快捷操作搜 `Rename selection`。在 `Rename to` 输入 `Icon`。在 `Preview` 里确认三行同名，点 `Rename`。

![三个不同名称统一成相同的 Content/Icon 图层路径](./assets/paths.svg)

3. 选中一个改名后的图标画框。按 **Q** 或点右栏顶部的 `Multi-edit variants`。若漏选了一个变体，检查它的图标画框是否也直接放在 **Content** 下。
4. 统一设为 **W 20、H 20**。按 **Q** 退出后再单独调禁用态。多选文字层时按 **Enter** 会同时改写所有选中文字的内容。
5. 导出画框需要编号时，单独选中这些外框，再打开 `Rename`。在 `Rename to` 输入 `Preview-`，点 `Number ↑`，将 `Start ascending from` 设为 **1**。预览顺序反了就用 `Number ↓`。内部匹配层保持同名。

![多重编辑同步所有图标画框，编号只用于外层导出画框](./assets/scope.svg)
