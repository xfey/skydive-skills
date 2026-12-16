---
name: illustrator-dynamic-symbols
title: "动态符号：实例外观覆盖与共享几何形状"
description: "动态符号允许单独修改实例的填充和描边，同时让各实例的几何形状关联到同一个定义。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [动态符号, 实例, 外观覆盖, 符号定义]
sources:
  - title: "创建和放置符号"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/traces-mockups-symbols/create-and-place-symbols.html"
  - title: "“符号”面板选项"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/traces-mockups-symbols/symbols-panel-options.html"
  - title: "编辑符号"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/traces-mockups-symbols/edit-symbols.html"
---

# 动态符号：实例外观覆盖与共享几何形状

符号实例可整体移动、旋转或缩放。动态符号还允许单独修改内部组件的外观。

1. **定义符号**　将选中的矢量路径拖入 `窗口 > 符号`（**Shift+Cmd+F11**，Windows **Shift+Ctrl+F11**）。在**符号选项**中选**动态符号**并命名。
2. **置入实例**　每次把缩略图拖到画板都会创建一个关联实例。用**选择工具**（**V**）变换整个实例。

![一个定义复用三次 · 主符号中的两条路径 · 三个关联实例](./assets/setup.svg)

3. **覆盖外观**　取消选择，再用**直接选择工具**（**A**）单击内部组件，修改填充或描边。其他实例保留各自的颜色。
4. **编辑定义**　双击面板缩略图，修改共享路径后按 **Esc**。各实例同步更新形状，对应组件保留本地配色。
5. **解除关联**　选中一个实例，点**断开与符号的链接**即可独立修改路径。该副本不再随符号定义更新。

![区分实例修改与整体修改 · 各自调整内圆填色 · 编辑主符号同步拉长尖角](./assets/result.svg)
