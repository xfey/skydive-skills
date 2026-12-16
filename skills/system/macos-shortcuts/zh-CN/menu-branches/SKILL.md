---
name: macos-shortcuts-menu-branches
title: "从菜单中选取与分支结果"
description: "让每个选项执行各自的操作，并在结束菜单处汇合。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["从菜单中选取", "结束菜单", "菜单结果"]
sources:
  - title: "使用“从菜单中选取”操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdd7bf369da/7.0/mac/26"
  - title: "控制操作流 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd25a01237e/7.0/mac/26"
---

# 从菜单中选取与分支结果

让每个选项执行各自的操作，并在结束菜单处汇合。

1. 搜索**从菜单中选取**并填写提示。修改初始选项名称，点按 **+** 增加选项。

2. 每个选项会在下方生成对应标记。将该选项的操作拖到对应标记和下一标记之间。

3. 可在标签中插入变量以显示运行时的值。标签用于描述路径，不会自动成为输出。

![从菜单中选取 — 单选 · 选项 A — 文本 → A · 选项 B — 文本 → B](./assets/diagram.svg)

4. 要返回标签本身，可在各分支末尾添加包含该值的**文本**。仅选中的分支会执行。

5. 将共用操作放到**结束菜单**下方，使用菜单结果作为输入。若要从动态数据中多选，请用**从列表中选取**。
