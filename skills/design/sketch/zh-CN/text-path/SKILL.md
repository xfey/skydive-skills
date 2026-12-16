---
name: sketch-text-path
title: "沿路径排字与字形转轮廓"
description: "让可编辑文本吸附形状路径，解除吸附或将单字转为矢量编辑。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["路径文字", "转轮廓", "字形"]
sources:
  - title: "Text"
    url: "https://www.sketch.com/docs/designing/text/"
  - title: "Vector editing"
    url: "https://www.sketch.com/docs/designing/vector-editing/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# 沿路径排字与字形转轮廓

在 **Layer List** 将文字层紧放在引导形状上方。选文字层并用 **Text → Text on Path**。

- 将文字拖近形状，直到吸附轮廓。修改文案选文字层，修改曲线选下方形状。

- 双击文字编辑。沿曲线排字需要调整长度时，用 **⌃⌥L** 或 **⌃⌥T** 放宽或收紧字距。

![可编辑文字沿圆弧排列，转轮廓后各字形独立成路径](./assets/text-path.svg)

- 再次选文字层用 **Text → Text on Path** 可解除路径绑定，文字仍可编辑。

- 需要改字形轮廓时先用 **⌘D** 备份可编辑文本。选副本并用 **Layer → Convert to Outlines**（⌥⌘O）。

- 展开生成的组，选字形后按 **Return** 编辑锚点。各字符已成为几何形状，改字体不会再影响它们。
