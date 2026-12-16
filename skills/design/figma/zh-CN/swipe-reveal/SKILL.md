---
name: figma-swipe-reveal
title: "智能动画与拖拽交互（Smart animate / On drag）"
description: "按名称和层级跨画框匹配图层，插值位置并控制拖拽松手后的过渡。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [智能动画, 拖拽交互, 拖拽过渡, 裁剪内容, 微交互, Smart animate]
sources:
  - title: "Smart animate layers between frames"
    url: "https://help.figma.com/hc/en-us/articles/360039818874-Smart-animate-layers-between-frames"
  - title: "Prototype triggers"
    url: "https://help.figma.com/hc/en-us/articles/360040035834-Prototype-triggers"
  - title: "Play your prototypes"
    url: "https://help.figma.com/hc/en-us/articles/360040318013-Play-your-prototypes"
---

# 智能动画与拖拽交互（Smart animate / On drag）

**On drag** 负责触发，**Smart animate** 对两个状态中匹配图层的变化属性做插值。

- 用快捷操作 **Cmd+K**（Windows **Ctrl+K**）中的 **Frame selection** 把联动图层包成画框。用 **Cmd+D**（Windows **Ctrl+D**）复制顶层画框，保留内部图层名及嵌套关系。

- 在目标画框中调整运动图层的 **X** 或 **Y**，静止层坐标保持一致。目标 X 减去起点 X 为负时向左移动。

- 父框开启 **Clip content** 可裁去移出边界的部分。上层需要持续遮盖下层时，两端保持相同的图层顺序。

![视口保持固定，前景层改变 X 并被边界裁剪](./assets/offset.svg)

- 按 **Shift+E** 打开 **Prototype**，从拖拽热区连到目标画框。选 **On drag → Navigate to → Smart animate**。反向拖拽需另建连线。

- **缓动和时长** 控制松手后的收尾，可从 **Ease out**、**200 ms** 起调。若图层淡入淡出，在 Prototype 中悬停检查另一端的匹配高亮。

![同路径图层可插值位移，父层改名会中断匹配](./assets/matching.svg)
