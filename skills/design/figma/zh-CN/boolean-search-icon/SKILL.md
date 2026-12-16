---
name: figma-boolean-search-icon
title: "布尔运算、描边轮廓化与路径拼合"
description: "按重叠区域和层级选择布尔操作，区分描边轮廓化与合并矢量路径的作用。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [布尔运算, 减去顶层, 描边轮廓化, 拼合, SVG, 矢量编辑]
sources:
  - title: "Boolean operations"
    url: "https://help.figma.com/hc/en-us/articles/360039957534-Boolean-operations"
  - title: "Convert strokes to vector paths"
    url: "https://help.figma.com/hc/en-us/articles/33052305733015-Convert-strokes-to-vector-paths"
  - title: "Flatten layers"
    url: "https://help.figma.com/hc/en-us/articles/30101373312279-Flatten-layers"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 布尔运算、描边轮廓化与路径拼合

布尔组保留源图层。展开 **Layers** 中的组，可以修改轮廓或调整叠放顺序。

- **Boolean operations → Subtract selection** 用上层形状从底层扣除区域。按 **Option+Shift+S**（Windows **Alt+Shift+S**）或在快捷操作 **Cmd+K**（Windows **Ctrl+K**）搜 **Subtract selection**。

- **Intersect selection** 只保留公共交集。两个形状用 **Exclude selection** 则去掉交集，保留各自外侧区域。

![同心形状相减后，环宽等于直径差的一半](./assets/subtract.svg)

- **Outline stroke** 将描边的宽度、端点和连接转为填充轮廓。与填充形状运算前，右击描边层选择该命令，或按 **Option+Cmd+O**（Windows **Ctrl+Alt+O**）。

- **Union selection** 合并覆盖区域。选中轮廓与形状，按 **Option+Shift+U**（Windows **Alt+Shift+U**），仍可展开编辑子层。

- **Flatten** 将选中结果拼合为矢量层。先用 **Cmd+D**（Windows **Ctrl+D**）保留可编辑副本，再按 **Option+Shift+F**（Windows **Alt+Shift+F**）。一个矢量层内仍可有多条轮廓。

![开放描边先转轮廓，再与闭合形状取并集并拼合](./assets/union.svg)
