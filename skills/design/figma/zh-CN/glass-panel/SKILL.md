---
name: figma-glass-panel
title: "背景模糊、图层模糊与玻璃折射"
description: "区分前景与背景的模糊范围，调整磨砂透明度和玻璃边缘折射。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [毛玻璃, 背景模糊, 玻璃效果, 折射]
sources:
  - title: "Apply effects to layers"
    url: "https://help.figma.com/hc/en-us/articles/360041488473-Apply-effects-to-layers"
  - title: "Illustrate a flower vase using shapes, transforms, and the glass effect"
    url: "https://help.figma.com/hc/en-us/articles/38456797147415-Illustrate-a-flower-vase-using-shapes-transforms-and-the-glass-effect"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 背景模糊、图层模糊与玻璃折射

**Layer blur** 模糊选中图层，选组时也影响内部内容。**Background blur** 处理背后的画面。

- 在 **Effects → +** 选择模糊类型。图层不透明度保持 100%，降低 **Fill** 不透明度露出背景。完全不透明的填充会挡住背景模糊。

- **Uniform** 全层采用同一强度。**Progressive** 可设方向与起止强度。纯色背景下模糊变化不明显。

- 需要保持前景文字清晰时，对文字下方的底层使用 **Background blur**。填充不透明度与模糊半径分别调节。通过快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Select all with same effect** 批量调整使用相同效果的表面。

![背景虚化，前景文字清晰，右侧示意折射边缘](./assets/glass-panel.svg)

- 同层的 **Glass** 与 **Background blur** 只有排在前面的启用项会渲染。比较时将一种效果切换成另一种。

- **Refraction** 控制折射，**Depth** 控制边缘宽度，**Frost** 柔化中心，**Dispersion** 控制色散。用 **Light angle** 调高光方向。SVG 导出不支持 Glass。
