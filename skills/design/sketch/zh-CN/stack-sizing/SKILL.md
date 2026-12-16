---
name: sketch-stack-sizing
title: "堆栈尺寸、换行与上下限"
description: "用 Fit、Fill、Fixed 和 Relative 分配空间，控制换行时机与尺寸上下限。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["适应内容", "填满", "固定尺寸", "换行", "最小尺寸"]
sources:
  - title: "Stack Layout"
    url: "https://www.sketch.com/docs/designing/stack-layout/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# 堆栈尺寸、换行与上下限

选堆栈（⌘L 可创建），在 **Inspector → Layout** 分别设置两轴。常说的 Hug 在 Sketch 中叫 **Fit**。

- **Fit** 按内容和内边距定尺寸。拖堆栈边缘会切为 **Fixed**，双击该边恢复 Fit。普通子项中只有文本支持 Fit。

- 对子项或嵌套堆栈按住 **⌥** 双击边缘设为 **Fill**。内宽 240，扣除定宽项 60 和两处间距各 10，两个 Fill 项各得 80。

![内宽 240，由一个定宽项和两个等宽填充项占用](./assets/stack-sizing.svg)

- **Relative** 按比例分配。宽 100 的一行无间距和内边距时，定宽项占 50，两个 50% 项各占 25。

- 在弹性轴开启 **Constrain Size**，用绝对值设上下限。切为 Fixed 会隐藏并记住限制，手动关闭控件会清空限制。

- 开启 **Stack → Wrap** 时，水平堆栈固定宽度，垂直堆栈固定高度。用 **Ignore stack layout**（⇧⌘I）让选中项退出自动排列。
