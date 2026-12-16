---
name: figma-route-strokes
title: "虚线描边、端点与可变宽度"
description: "设置虚线节奏与端点形状，通过宽度节点控制实线的渐细变化。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [虚线描边, 可变宽度, 锥形线条, 端点]
sources:
  - title: "Apply and adjust stroke properties"
    url: "https://help.figma.com/hc/en-us/articles/360049283914-Apply-and-adjust-stroke-properties"
  - title: "Edit vector layers"
    url: "https://help.figma.com/hc/en-us/articles/360039957634-Edit-vector-layers"
---

# 虚线描边、端点与可变宽度

宽度轮廓适用于无分支路径，描边不能使用虚线或动态样式。

- **Stroke → Advanced stroke settings → Basic → Dashed** 按像素设置 **Dash** 与 **Gap**。选 **Custom** 可交替输入多组线段和间距长度。

- **Dash cap** 设置端点。**None** 在指定长度处结束，**Round** 与 **Square** 两端各延伸半个描边宽度。

- 点线可用 **Dash 1 px**、**Round**，间距大于描边宽度。若端点相连，继续增加 **Gap**。

![同一曲线的三种处理，最后一条中段加粗](./assets/route-strokes.svg)

- 要做渐细效果，选实线按 **Enter**，点 **Variable width**。单击路径添加宽度点，拖动手柄或输入宽度。

- 沿路径拖动宽度点可移动过渡位置，按 **Delete** 删除该点。分支路径先复制，再用快捷操作 **Cmd+K**（Windows **Ctrl+K**）中的 **Split vector** 拆分。
