---
name: word-style-types
title: "段落样式、字符样式与链接样式"
description: "按选区范围选择样式类型，用样式基准控制格式如何传递给派生样式。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["样式", "链接样式", "标题 1", "样式基准"]
sources:
  - title: "在 Word 中自定义或创建新样式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/customize-or-create-new-styles"
  - title: "Understanding Styles in Microsoft Word - A Tutorial in the Intermediate Users Guide to Microsoft Word"
    url: "https://www.addbalance.com/usersguide/styles.htm"
  - title: "Word 中的键盘快捷方式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/accessibility/word/keyboard-shortcuts-in-word"
---

# 段落样式、字符样式与链接样式

**段落样式**包含间距、大纲级别和字体设置。**字符样式**只改变段内文字。

1. 打开`开始 > 样式窗格 > 新建样式`（Windows 点`开始 > 样式`右下角的启动器，再点**新建样式**）。保存前选定**样式类型**。

2. 对**链接（段落和字符）**样式，只选词组就只改字符。取消选区后在段内应用则整段生效。Windows 的**禁用链接样式**可关闭字符用法。

![选区边界决定样式范围](./assets/style-types.svg)

3. 用**样式基准**指定继承来源。子样式未另设字体时会跟随基准字体变化。**后续段落样式**决定回车后新段采用的样式。

4. 按 `⌘⌥1`（`Ctrl+Alt+1`）套用标题 1，换用 2 或 3 可套用下级标题。在样式上选**修改 > 格式 > 段落**可统一调整所有实例。
