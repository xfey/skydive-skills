---
name: figma-batch-edit-variants
title: "批量重命名与变体多重编辑"
description: "统一图层路径，联动编辑变体中的匹配层，为独立选区批量编号。"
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

# 批量重命名与变体多重编辑

**Rename selection** 修改选区内的名称。**Multi-edit variants** 根据名称和嵌套结构查找对应图层。

- 在 **Layers** 展开组件集。按住 **Cmd**（Windows **Ctrl**）选择各变体中对应的子层，避开变体根层。

- 按 **Cmd+R**（Windows **Ctrl+R**）或在快捷操作 **Cmd+K**（Windows **Ctrl+K**）搜 **Rename selection**。在 **Rename to** 输入统一名称，核对 **Preview** 后点 **Rename**。

![同名父级下的子层统一命名后形成相同路径](./assets/paths.svg)

- 选中一个子层按 **Q**，进入 **Multi-edit variants**。若有漏选，对照各变体内子层深度和逐级父层名称。

- 一次修改 **W**、**H** 等共用字段。再按 **Q** 退出后可单独调整变体。多选文字层时按 **Enter** 会同时编辑文案。

- 在 **Rename to** 中用 **Number ↑ / Number ↓** 插入序号。设置 **Start ascending from** 并核对预览顺序。需要联动的子层仍保持同名。

![属性联动与独立编号使用不同的选区](./assets/scope.svg)
