---
name: word-paste-special-excel
title: "选择性粘贴、嵌入 Excel 对象与链接"
description: "在静态 Word 表格、可编辑工作簿副本与链接到 Excel 文件的区域之间选择。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["选择性粘贴", "粘贴链接", "Excel 工作表对象", "嵌入"]
sources:
  - title: "选择性粘贴 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/paste-special"
  - title: "在 Word 或 Outlook 中插入对象 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/insert-an-object-in-word-or-outlook"
---

# 选择性粘贴、嵌入 Excel 对象与链接

**选择性粘贴**决定对象类型和可编辑数据存放的位置。可选格式取决于源程序与操作系统。

1. 先保存 Excel 工作簿并复制区域。Mac 选`编辑 > 选择性粘贴`（Windows `开始 > 粘贴 > 选择性粘贴`）。若有**带格式文本（RTF）**，可用它生成 Word 表格。

2. 选**粘贴 > Microsoft Excel 工作表对象**可嵌入副本。双击后用 Excel 编辑，源工作簿的改动不会传给副本。

![粘贴方式与数据位置](./assets/paste-special-excel.svg)

3. Windows 选**粘贴链接**并指定工作表对象，引用已保存的源文件。右键点**更新链接**可刷新。移动工作簿后原链接路径可能失效。

4. Windows 用`文件 > 信息 > 编辑指向文件的链接`更换源或断开链接。Mac 可链接的格式较少，也可能没有该管理器。只需固定外观时选**图片**，单元格将无法编辑。
