---
name: rhino-selection-filters
title: "选取过滤器、子物件与已命名选集"
description: "按类型限制点选和框选，跨图层保存并调用选集。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["SelectionFilter", "SelectionFilterNone", "NamedSelections", "子物件", "框选", "跨选"]
sources:
  - title: "McNeel · Rhino 8 · SelectionFilter"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/selectionfilter.htm"
  - title: "McNeel · Rhino 8 · 功能快捷键"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/user_interface/shortcuts.htm"
  - title: "McNeel · Rhino 8 · NamedSelections"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/namedselections.htm"
---

# 选取过滤器、子物件与已命名选集

点击状态栏**过滤器**打开**选取过滤器** `_SelectionFilter`。点选、框选和跨选都会受限制。

- 从左向右框选完整包含的物件，从右向左跨选与边框相交的物件。按 Shift 添加，按 ⌘（Windows 用 Ctrl）移除。

- 用 **⇧⌘+单击**（Windows 用 **Ctrl+Shift+单击**）选取物件中的面、边缘或顶点。开启**子物件**可直接按这些类型过滤。

![选取过滤器、子物件与已命名选集 · 向右框选 / 向左跨选 / 子物件](./assets/controls.svg)

- 光标移至过滤工具列，按住 Shift 勾选类型，只过滤下一次选取。用**重置过滤器** `_SelectionFilterNone` 恢复默认。

- 在**已命名选集** `_NamedSelections` 保存当前选集。以后可从面板调用、替换成员或追加物件。
