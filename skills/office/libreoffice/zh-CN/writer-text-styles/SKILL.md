---
name: libreoffice-writer-text-styles
title: "段落样式与字符样式"
description: "分别控制整段结构与局部强调，集中更新样式定义。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "段落样式", "字符样式", "下一个样式"]
sources:
  - title: "Writer 中的样式"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/01/05130000.html"
  - title: "从选项中创建新样式"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/guide/stylist_fromselect.html"
  - title: "从选项中更新样式"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/guide/stylist_update.html"
---

# 段落样式与字符样式

在 Writer 按 `⌘T`（`F11`）打开`视图 > 样式`，用列表上方的图标切换样式类别。

1. 将光标置于段落，双击**段落样式**中的条目。间距、缩进和大纲级别作用于整段。

2. 先选取文字再套用**字符样式**。只有其中明确设置的属性会覆盖段落字体设置。

![段落 · 字符 · 后续样式](./assets/writer-text-styles.svg)

3. 用**根据选中内容新建样式**提取格式。上级样式决定继承关系，后续样式决定按回车后新段落的格式。

4. 右击样式进行编辑可更新所有使用处。**更新选中样式**则把当前格式写回定义。
