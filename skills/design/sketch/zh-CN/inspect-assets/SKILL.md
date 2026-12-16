---
name: sketch-inspect-assets
title: "网页检查、资源与设计令牌"
description: "在浏览器测量嵌套层、复制 CSS，下载单项资源、ZIP 包或设计令牌。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["检查模式", "开发交付", "CSS", "JSON", "设计令牌"]
sources:
  - title: "Inspect"
    url: "https://www.sketch.com/docs/developer-handoff/inspect/"
  - title: "Export"
    url: "https://www.sketch.com/docs/developer-handoff/export/"
  - title: "Web app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/web/"
---

# 网页检查、资源与设计令牌

在浏览器打开工作区文件并点 **Inspect**（I）。查看者需有 **Can download and inspect** 权限。被遮挡的图层可从 Layer List 选择。

- 选参照层并悬停另一层读距离。悬停时按 **⌘** 穿透组。实例可用 **Open Component Source** 查看源。

- 点检查器顶部 **Copy CSS**。点颜色标签复制当前格式的色值，点共享样式标题复制名称与路径。

![选中层可查尺寸与 CSS，文档详情提供批量下载](./assets/inspect-assets.svg)

- 选层后点 **Export as**，设置分辨率、前后缀与格式，再点 **Export**。多种输出可加行。

- 批量下载用 **Document Details → Export Assets → Download Assets (ZIP)**。若不可用，在 Mac 文档添加切片或设 **Make Exportable**。

- 在 **Document Details → Export Design Tokens** 中，颜色支持 CSS 或 JSON，可选 RGB、十六进制或 HSL。图层与文本样式仅支持 JSON。点 **Download Tokens**。
