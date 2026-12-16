---
name: miro-pdf-export
title: "PDF 页序、栅格压缩与矢量质量"
description: "按画框分页或输出整张单页，并用矢量 PDF 保持链接可点击。"
app: miro
app_name: "Miro"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["PDF", "一框一页", "压缩位图", "高质量矢量"]
sources:
  - title: "How to export your board"
    url: "https://help.miro.com/hc/en-us/articles/360017572754-How-to-export-your-board"
  - title: "Frames"
    url: "https://help.miro.com/hc/en-us/articles/360018261813-Frames"
  - title: "Toolbars"
    url: "https://help.miro.com/hc/en-us/articles/360017730553-Toolbars"
---

# PDF 页序、栅格压缩与矢量质量

按画框分页或输出整张单页，并用矢量 PDF 保持链接可点击。

1. 打开 `Frames and layers → Frames`。拖动画框条目调整页序。未入框的内容先按 `F` 建框，每个导出的画框对应一页。

2. 整套用 `Main menu → Board → Export → Save as PDF`。部分页面可按住 `Shift` 点框名，或框选 → `Filter → Frames`，再选 `… → Export as PDF`。

3. 选 `Small file size` 获得压缩的栅格版，嵌入链接不可点击。`Best quality` 用矢量输出保留原生对象缩放质量和可点击链接。

![一框一页 · 压缩位图 · 高质量矢量](./assets/diagram.svg)

4. 支持矢量的方案中，要合成单页可按 `⌘A`（`Ctrl+A`）全选 → `… → Create frame`。选该框 → `… → Export as image` 并指定矢量 PDF。

5. 点 `Export`。免费团队不能导出无水印高分辨率文件。矢量 PDF 中的位图细节仍受上传原图限制，评论不会导出。
