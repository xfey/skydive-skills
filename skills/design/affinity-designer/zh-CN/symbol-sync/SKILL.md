---
name: affinity-designer-symbol-sync
title: "符号实例与选择性同步"
description: "保持几何联动，同时让某个实例单独覆盖指定属性。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["同步", "局部填充", "分离", "符号"]
sources:
  - title: "Affinity Designer 2 · 符号"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/SymbolsAssets/symbols.html"
  - title: "Affinity Designer 2 · 符号面板"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Panels/symbolsPanel.html"
  - title: "Affinity Designer 2 · 键盘快捷方式"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# 符号实例与选择性同步

保持几何联动，同时让某个实例单独覆盖指定属性。

1. 选中图稿，用**窗口 > 符号 > 创建**或**图层 > 创建符号**，按 **⌘⇧K**（**Ctrl+Shift+K**）。将缩略图拖到页面或另一画板上创建实例。

2. 启用**同步**，在**图层**面板展开符号并编辑内容。修改会传递到关联实例。将新图层拖入符号组即可将其纳入共享设计。

![符号实例与选择性同步 · 同步 · 局部填充 · 分离](./assets/controls.svg)

3. 若只需改变填充，关闭**同步**，修改某一实例中子对象的填充，再开启**同步**。未改动的属性仍联动。橙色虚线条标识有局部修改的内容。

4. 选中一个实例，单击**分离**将它变为普通对象。右键单击面板缩略图并选**删除符号**会删除定义并解除全部实例的关联。
