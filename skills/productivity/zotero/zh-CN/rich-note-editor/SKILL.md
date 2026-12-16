---
name: zotero-rich-note-editor
title: "富文本笔记、LaTeX、代码块与引注"
description: "用输入语法设置结构与公式，插入可追溯的引注，并在当前笔记内查找。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["格式化文本", "数学公式块", "插入引注", "LaTeX"]
sources:
  - title: "Zotero · Notes"
    url: "https://www.zotero.org/support/notes"
  - title: "Zotero 8 · zh-CN · note-editor.ftl"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/note-editor.ftl"
  - title: "Zotero note editor · Input rules"
    url: "https://github.com/zotero/note-editor/blob/master/src/core/input-rules.js"
---

# 富文本笔记、LaTeX、代码块与引注

打开笔记选**格式化文本 > 标题2**，也可在段首输入 `##` 再按空格。输入 `>` 加空格可生成**引用**块。

1. 输入 `$x^2$` 后按空格得到行内公式。空行输入 `$$` 加空格或选择**数学公式块**，再输入 `\frac{a}{b}` 等 LaTeX 表达式。

2. 在空段落开头连续输入三个反引号可创建代码块。短代码片段可在两侧各加一个反引号作为行内代码。

![## + 空格 → 标题2 · $$ + 空格 → 数学公式块 · 三个反引号 → 代码块](./assets/rich-note-editor.svg)

3. 用**插入引注**搜索文献，或把文库条目拖入已打开的编辑器。拖入阅读器注释时默认带入摘录及来源引注。

4. 焦点在笔记内时按 `⌘F`（`Ctrl+F`）打开**查找替换**。点**替换**处理一处，点**全部替换**处理当前笔记。
