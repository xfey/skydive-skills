---
name: indesign-epub-layout
title: "可重排与固定版面 EPUB 导出"
description: "选择阅读方式，定义内容顺序并按标题样式拆分可重排章节。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["EPUB", "可重排版面", "固定版面", "文章", "导出标记"]
sources:
  - title: "导出到 EPUB"
    url: "https://helpx.adobe.com/cn/indesign/desktop/save-export-and-publish/export-to-epub/export-to-epub.html"
  - title: "InDesign 中的 EPUB 导出选项"
    url: "https://helpx.adobe.com/cn/indesign/desktop/save-export-and-publish/export-to-epub/epub-export-options.html"
  - title: "将样式映射到导出标签"
    url: "https://helpx.adobe.com/cn/indesign/desktop/format-and-style-text/text-styles/map-styles-to-export-tags.html"
  - title: "创建和管理文章"
    url: "https://helpx.adobe.com/cn/indesign/desktop/save-export-and-publish/export-to-html-and-web/create-and-manage-articles.html"
---

# 可重排与固定版面 EPUB 导出

可重排 EPUB 按阅读器设置重新分页。固定版面保留页面坐标，整页缩放。

1. **格式**　按 `⌘E`（`Ctrl+E`）执行 `文件 > 导出`。可调整字号时选 EPUB（可重排版面），依赖空间关系时选 EPUB（固定版面）。固定版面使用 EPUB 3。

2. **顺序**　在 `窗口 > 文章` 编排要导出的项目。可重排导出时选与文章面板相同，避免按页面位置推断。将插图锚定在文章中以跟随相关文字。

![可重排版面 · 视口变窄后重新断行 · 固定版面 · 按原页面比例缩小](./assets/epub-layout.svg)

3. **结构**　在导出标记的 EPUB 和 HTML 中把段落样式映射到 `h1`、`h2` 或 `p`。主标题启用拆分文档，导出时选基于段落样式导出标记。导航选多层级（目录样式）。

4. **固定页面**　用跨页控制保留对页或将跨页转换为横向页面。在对象导出选项中填入图像替代文本，并在不同视口尺寸下查看导出的 EPUB。
