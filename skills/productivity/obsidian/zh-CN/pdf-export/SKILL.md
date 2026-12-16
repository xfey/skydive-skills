---
name: obsidian-pdf-export
title: "PDF 页面尺寸、标题与打印样式"
description: "设定纸张、页边距和缩放，用 CSS 单独控制打印页面。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["导出为 PDF", "页面尺寸", "页边距", "缩放百分比"]
sources:
  - title: "Obsidian 帮助 · PDF"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E9%93%BE%E6%8E%A5%E7%AC%94%E8%AE%B0%E4%B8%8E%E6%96%87%E4%BB%B6/PDF.md"
  - title: "Obsidian 帮助 · CSS 代码片段"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%89%A9%E5%B1%95%20Obsidian/CSS%20%E4%BB%A3%E7%A0%81%E7%89%87%E6%AE%B5.md"
---

# PDF 页面尺寸、标题与打印样式

桌面版以浅色样式渲染当前笔记并导出 PDF。打印规则可单独改变导出版面。

1. 打开`更多选项 > 导出为 PDF`，也可按 `⌘P`（`Ctrl+P`）执行**导出为 PDF**。正文已有标题时可关闭**将笔记名作为标题**。

2. 在**页面尺寸**选择 A3、A4、A5、Legal、Letter 或 Tabloid。开启**横向打印**可为宽表格增加横向空间。

![页边距与纸张方向](./assets/pdf-export.svg)

3. **页边距**可选**默认**、**小**或**无**。**缩放百分比**为 100 时保持原尺寸，降低后每页可容纳更多内容。点**导出**并选择保存位置。

4. 要在二级标题前分页，把 `@media print { h2 { break-before: page; } }` 保存到 `.obsidian/snippets/` 下的 `.css` 文件。导出前在`设置 > 外观 > CSS 样式代码片段`重新加载并启用。
