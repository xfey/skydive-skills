---
name: obsidian-embeds
title: "笔记嵌入、图片尺寸与 PDF 页码"
description: "嵌入持续更新的章节或块，缩放图片，设定 PDF 阅读器的起始页和高度。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["附件", "PDF", "复制到选区的链接"]
sources:
  - title: "Obsidian 帮助 · 插入文件"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E9%93%BE%E6%8E%A5%E7%AC%94%E8%AE%B0%E4%B8%8E%E6%96%87%E4%BB%B6/%E6%8F%92%E5%85%A5%E6%96%87%E4%BB%B6.md"
  - title: "Obsidian 帮助 · PDF"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E9%93%BE%E6%8E%A5%E7%AC%94%E8%AE%B0%E4%B8%8E%E6%96%87%E4%BB%B6/PDF.md"
  - title: "Obsidian 帮助 · 内部链接"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E9%93%BE%E6%8E%A5%E7%AC%94%E8%AE%B0%E4%B8%8E%E6%96%87%E4%BB%B6/%E5%86%85%E9%83%A8%E9%93%BE%E6%8E%A5.md"
---

# 笔记嵌入、图片尺寸与 PDF 页码

在内部链接前加 `!` 原位展示目标内容，去掉前缀即可恢复普通链接。

1. 输入 `![[` 并选择文件。`![[笔记]]` 嵌入全文，`![[笔记#标题]]` 嵌入整节，`![[笔记#^id]]` 只嵌入一个块。源文件修改后嵌入内容随之更新。

2. 用 `![[image.png|320]]` 按像素指定宽度并等比缩放，或用 `![[image.png|320x180]]` 同时指定宽高。

![嵌入目标与尺寸参数](./assets/embeds.svg)

3. 用 `![[file.pdf#page=3&height=400]]` 在 400 像素高的阅读器中打开第 3 页。一个 `#` 后用 `&` 连接参数。

4. 要定位原文，在 PDF 选中文字，右键选择**复制到选区的链接**，得到带 `selection=` 的链接。内置嵌入参数包括页码和高度，`rect=` 矩形裁剪则需要 PDF++ 等扩展。
