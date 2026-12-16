---
name: sketch-text-sizing
title: "文本尺寸、基线与 OpenType"
description: "用 Fit 和 Fixed 组合自动宽高，调整行高基线与字体特性。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["自动宽度", "自动高度", "固定尺寸", "字体特性", "基线"]
sources:
  - title: "Text"
    url: "https://www.sketch.com/docs/designing/text/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# 文本尺寸、基线与 OpenType

用 **Insert → Text**（T）单击创建伸展文字或拖出文本框。在检查器分别设 **Width** 和 **Height**。

- **Auto Width** 对应宽高都设 Fit，文本框随行长伸展。**Auto Height** 用 Fixed 宽、Fit 高，换行时高度自动增加。

- **Fixed Size** 对应两轴都设 Fixed，内容变动时框体尺寸不变。某轴需跟随父级时选 **Relative**。

![同样的文字分别横向展开、自动换行或保持框体尺寸](./assets/text-sizing.svg)

- 字距、行高和段距分别设置。清空 **Line** 后按 **Return** 恢复自动行高。手动改行高时首行基线保持不动。

- 选中文字用 **Text → OpenType Features**，启用字体支持的替代字形、连字或数字形式。可选项取决于字体。

- 可变字体在检查器调变化轴。**⌃⌥L** 加宽字距，**⌃⌥T** 收紧字距，均可独立于字重调整。
