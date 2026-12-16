---
name: illustrator-dynamic-symbols
title: "用动态符号管理一组不同配色的图标"
description: "给每个实例单独换色，修改符号时同步更新整组图标的结构。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [动态符号, 实例, 局部改色, 图标]
sources:
  - title: "创建和放置符号"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/traces-mockups-symbols/create-and-place-symbols.html"
  - title: "“符号”面板选项"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/traces-mockups-symbols/symbols-panel-options.html"
  - title: "编辑符号"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/traces-mockups-symbols/edit-symbols.html"
---

# 用动态符号管理一组不同配色的图标

把地图标记的外形和内圆保留为两条路径。外形统一，内圆颜色区分类别。

1. 选中两条填色路径，拖进 `窗口 > 符号`。在**符号选项**中命名为 **Pin**，设**符号类型 > 动态符号**。
2. 从面板拖两次符号缩略图到画板，连同原来的实例共三个关联标记。

![一个定义复用三次，主符号中的两条路径，三个关联实例](./assets/setup.svg)

3. 取消全选，用**直接选择工具（A）**单击第二个实例内部的圆，换填色。第三个实例同样操作，另选一种颜色。
4. 双击**符号**面板中的 **Pin** 缩略图，拉长外轮廓底部尖角，再按 **Esc**。三个尖角一起变化，内圆保留各自配色。
5. 若某个标记要单独改结构，按 **V** 只选该实例，点**断开与符号的链接**。之后它不再同步主符号的修改。

![区分实例修改与整体修改，各自调整内圆填色，编辑主符号同步拉长尖角](./assets/result.svg)
