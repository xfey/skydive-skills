---
name: word-columns-breaks
title: "分栏、栏高平衡与手动分栏符"
description: "为局部文字分栏，分别设置栏宽并指定文字转入下一栏的位置。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["分栏", "分栏符", "连续", "栏宽相等"]
sources:
  - title: "插入分栏符 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/insert-a-column-break"
  - title: "插入分节符 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/insert-a-section-break"
  - title: "Word 中的键盘快捷方式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/accessibility/word/keyboard-shortcuts-in-word"
---

# 分栏、栏高平衡与手动分栏符

横排从左到右时，Word 先自上而下排满一栏，再进入右栏。连续分节符可在页中结束分栏。

1. 选完整段落，打开`布局 > 分栏 > 更多分栏`（Mac 也可用`格式 > 分栏`）。应用于**所选文字**，前后段落保留通栏。

2. 设**栏数**与**间距**，清除**栏宽相等**可逐栏设宽。勾选**分隔线**在栏间绘制竖线。

![两栏节内的文字流向](./assets/columns-breaks.svg)

3. 按 `⌘⇧Return`（`Ctrl+Shift+Enter`）插入`布局 > 分隔符 > 分栏符`，后文转到下一栏。若已在最后一栏则转到下一页。

4. 要平衡末页栏高，在末尾插入`分隔符 > 连续`分节符，后节设为**一栏**。已有手动分栏符会影响自动平衡。
