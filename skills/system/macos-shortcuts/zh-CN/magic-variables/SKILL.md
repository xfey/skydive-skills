---
name: macos-shortcuts-magic-variables
title: "魔法变量与来源操作"
description: "将栏位关联到较早的输出，追溯记号来源或清除绑定。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["魔法变量", "插入变量", "选择变量", "显示"]
sources:
  - title: "使用变量 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdd02c2780c/7.0/mac/26"
  - title: "调整变量 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apda36b9018b/7.0/mac/26"
---

# 魔法变量与来源操作

将栏位关联到较早的输出，追溯记号来源或清除绑定。

1. 按住 Control 键点按文本栏中的插入位置，选`插入变量 > 选择变量`，即可在操作下方显示蓝色输出记号。

2. 点按产生结果的操作下方的记号。可跨过中间操作，在后面的多个栏位复用它。

3. 对于弹出式菜单或复选框，按住 Control 键点按控件本身并选**选择变量**。动态开关用 1 表示开、0 表示关。

![插入变量 — 选择变量 → 蓝色记号 — 先前的结果 → 显示 — 来源操作](./assets/diagram.svg)

4. 点按记号，编辑**变量名称**可更改所有引用的名称。点按**显示**会滚动至来源操作并高亮显示。

5. 将插入点放在行内记号之后按 Delete 键。对于参数，按住 Control 键点按记号并选**清除**。
