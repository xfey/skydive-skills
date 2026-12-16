---
name: figma-handoff-annotations
title: "间距标注、属性注释与开发资源链接"
description: "保存尺寸标注、引用实时图层属性，按组件或实例范围关联实现链接。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [设计标注, 间距测量, 开发资源, 开发交付]
sources:
  - title: "Add measurements and annotate designs"
    url: "https://help.figma.com/hc/en-us/articles/20774752502935-Add-measurements-and-annotate-designs"
  - title: "Link Dev resources to layers in Dev Mode"
    url: "https://help.figma.com/hc/en-us/articles/15023231995927-Link-Dev-resources-to-layers-in-Dev-Mode"
  - title: "Dev Mode statuses and notifications"
    url: "https://help.figma.com/hc/en-us/articles/26781702258583-Dev-Mode-statuses-and-notifications"
---

# 间距标注、属性注释与开发资源链接

付费方案下用 Full 席位编辑。保存的间距标注会留在文件里，按住 **Option**（Windows **Alt**）测距只临时显示。

- **Measurement**（**Shift+M**）。悬停图层，从边缘拖至另一层。拖动尺寸线避开内容，双击可编辑标注文字。

- **Annotation**（**Shift+T**）。点击目标层写说明。通过 **+ Property** 引用随设计更新的属性值。

- 使用分类菜单中的 **Development**、**Interaction**、**Accessibility** 或 **Content**。右击注释可按分类筛选。

![间距标注与关联属性配合交互说明](./assets/handoff-annotations.svg)

- 按 **Shift+D** 进开发模式，选图层，点 **Inspect → Layer options → Add a dev resource link**。粘贴规范链接并按 **Enter**。

- 主组件的资源由全部实例继承。添加到实例的链接仅作用于本实例。交付外层画框时，可在快捷操作 **Cmd+K**（Windows **Ctrl+K**）搜 **Mark as ready for dev**。
