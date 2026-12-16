---
name: numbers-applescript
title: "在脚本编辑器中查看 Numbers 表格对象"
description: "通过脚本词典准确定位文稿、工作表、表格和单元格。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["AppleScript", "脚本编辑器", "词典", "单元格"]
sources:
  - title: "在 Mac 上的“脚本编辑器”中查看 App 的脚本词典 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/script-editor/scpedt1126/mac"
  - title: "在 Mac 上的 Numbers 表格中使用工作表 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/use-sheets-tan51dd0e058/16.0/mac/1.0"
  - title: "在 Mac 上的 Numbers 表格中添加或删除表格 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tandfc7ebc28/mac"
---

# 在脚本编辑器中查看 Numbers 表格对象

通过脚本词典准确定位文稿、工作表、表格和单元格。

1. 在**脚本编辑器**中选取`窗口 > 资源库`，连按 Numbers 表格，从语言菜单选取 **AppleScript**。也可用`文件 > 打开词典`选择 Numbers 表格。

2. 选择套件查看类和属性。按 `document → sheet → table → cell` 的包含顺序定位。同一工作表中的每个表格都可能有 B2。

3. 在新脚本中输入 `tell application "Numbers" to get name of every sheet of front document`。打开电子表格后按 ⌘R，在结果窗格列出工作表名称。

![文稿 → 最前面的文稿 → 第 1 张工作表 · 表格 → 第 1 个表格 → 单元格 B2 · 属性 → value → 结果](./assets/diagram.svg)

4. 用 `tell application "Numbers" to get value of cell "B2" of table 1 of sheet 1 of front document` 读取单元格。数字索引从 1 开始。

5. 将 `table 1` 和 `sheet 1` 换成带引号的名称，如 `table "数据" of sheet "输入"`，即可在对象重排后按名称定位。中文界面仍使用英文脚本术语。
