---
name: affinity-designer-slice-formats
title: "切片格式、DPI 与尺寸倍率"
description: "为同一切片设置多种格式，并按文档分辨率预测输出尺寸。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["1 倍", "2 倍", "3 倍", "导出选项", "切片"]
sources:
  - title: "Affinity Designer 2 · 使用切片"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ExportPersona/exportSlices.html"
  - title: "Affinity Designer 2 · 使用导出角色导出"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ExportPersona/exportPersona.html"
  - title: "Affinity Designer 2 · 导出选项面板"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ExportPersona/exportOptionsPanel.html"
  - title: "Affinity Designer 2 · 切片面板（仅导出角色）"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ExportPersona/slicesPanel.html"
---

# 切片格式、DPI 与尺寸倍率

为同一切片设置多种格式，并按文档分辨率预测输出尺寸。

1. 在**导出角色 > 导出选项**中，**默认值**用于后续切片，**选取项**用于当前切片。选择格式并按支持情况设置压缩或品质。

2. 在**切片**中展开条目。格式下方的 **+** 追加另一种格式，例如在 PNG 之外添加 SVG。尺寸下方缩进的 **+** 为该格式增加倍率行。

![切片格式、DPI 与尺寸倍率 · 1 倍 · 2 倍 · 3 倍](./assets/controls.svg)

3. **72 DPI** 文档的 64 px 栅格切片，以 **1x / 2x / 3x** 输出为 **64 / 128 / 192 px**。**144 DPI** 时则为 **32 / 64 / 96 px**。需固定像素尺寸时可指定绝对大小。

4. 使用尺寸、格式或切片行的导出图标，可只输出该行或其下属项目。**导出切片 (n)** 输出所有勾选项的全部格式和尺寸。
