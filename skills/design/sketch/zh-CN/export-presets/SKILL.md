---
name: sketch-export-presets
title: "导出预设、倍率与文件名"
description: "混合使用倍率和目标尺寸导出，通过前后缀与预设组复用命名规则。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["导出预设", "倍率", "前缀", "后缀", "矢量格式"]
sources:
  - title: "Importing & exporting"
    url: "https://www.sketch.com/docs/designing/importing-and-exporting/"
  - title: "Presets"
    url: "https://www.sketch.com/docs/interface-and-settings/mac-app-settings/presets/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# 导出预设、倍率与文件名

选图层或框架点 **Inspector → Make Exportable**（⌘E）。从 **Preset Sets** 选预设组，或点 **+** 加行。每行生成一个文件。

- 在 **Size** 中，48 × 24 的图层按 **1x**、**2x**、**3x** 分别得到 48 × 24、96 × 48、144 × 72。默认是 1x PNG。

- 同样比例下，输入 **128w** 得 128 × 64，**128h** 得 256 × 128。用 **Prefix/Suffix** 加区分标记，例如后缀 **@2x**。

![同一 48 × 24 图层按三档倍率与一个固定宽度输出](./assets/export-presets.svg)

- 在 **Format** 选支持透明的 PNG、可调质量的 JPG 或 WebP，或矢量输出 SVG、PDF。切换矢量格式后倍率可能重置为 1x。

- 在 **Sketch → Settings → Export Presets** 新增并命名预设组，单选按钮指定默认组。在单层检查器移除一行只改变该层输出。

- 当前选区点 **Export Selected**。**File → Export → All Assets**（⇧⌘E）批量选择已标记资源。多页输出用 **File → Export → Export Frames to PDF**。
