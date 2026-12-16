---
name: numbers-shortcuts
title: "macOS 快捷指令中的 Numbers 表格操作"
description: "指定目标表格，按顺序向新行传值，并指定导出文件的去向。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["快捷指令", "添加行", "导出", "存储文件"]
sources:
  - title: "Mac 版 Numbers 表格的新功能 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan700f60676/mac"
  - title: "在 Mac 上创建自定义快捷指令 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/create-a-custom-shortcut-apd84c576f8c/mac"
  - title: "在 Mac 上的 Numbers 表格中导出为其他文件格式 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan3b922d4ad/mac"
---

# macOS 快捷指令中的 Numbers 表格操作

指定目标表格，按顺序向新行传值，并指定导出文件的去向。

1. 在 Mac 的**快捷指令**中点按 **+**。在操作列表搜索 **Numbers 表格**，连按某项操作或将其拖入编辑器。可用操作取决于已安装的 Numbers 表格版本。

2. 选择创建或打开电子表格的操作。添加行时分别指定电子表格、工作表和表格。一张工作表中可有多个独立表格。

3. 按目标列顺序提供一份值**列表**。将列表变量传给添加行操作，再选择操作提供的插入端。拼接成单段的字符串只代表一个值。

![输入 → 列表 → A · B · C · Numbers 表格 → 工作表 → 表格 → 添加行 · 输出 → 导出 → 存储文件](./assets/diagram.svg)

4. 在 Numbers 表格 14.4 或更高版本中转换文件时，添加 Numbers 表格导出操作，指定电子表格及输出格式，再将结果传给**存储文件**。

5. 点按快捷指令编辑器中的运行按钮。每次执行添加行操作都会增加一条记录。若只需转换文件，可仅使用文件输入、导出和存储操作。
