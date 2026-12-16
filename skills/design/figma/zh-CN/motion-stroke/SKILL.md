---
name: figma-motion-stroke
title: "Figma Motion 路径修剪与描边关键帧"
description: "为描边起点和终点分别设置关键帧，控制路径可见区间并导出动画。"
app: figma
app_name: "Figma"
app_version: "2026+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [Figma Motion, 路径修剪, 关键帧, 动图导出]
sources:
  - title: "Animate strokes with path trim"
    url: "https://help.figma.com/hc/en-us/articles/42200302811927-Animate-strokes-with-path-trim"
  - title: "Motion design fundamentals: Create a bouncy square animation"
    url: "https://help.figma.com/hc/en-us/articles/41295979657623-Motion-design-fundamentals-Create-a-bouncy-square-animation"
  - title: "Export animations from Figma"
    url: "https://help.figma.com/hc/en-us/articles/41307983648407-Export-animations-from-Figma"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Figma Motion 路径修剪与描边关键帧

Figma Motion 测试版中的 **Path trim** 要求描边居中。路径方向决定从哪端开始显示。

- 独立路径可先用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Frame selection** 包进画框，再切换到 Motion。选画框内矢量路径，设置 **Stroke → Center**，工具栏切到 **Motion**。开放路径可用 **Animations → Path** 预设。

- 开放与闭合路径均可手动设置。把播放头移至起始位置，在 **Stroke** 的 **Path trim start** 或 **Path trim end** 旁点 **Add keyframe**。

- 取值按路径长度从 **0% 到 100%**。Start 保持零，End 从零增至 100% 可逐步显示描边。增大 Start 会擦去前段。

![终点在时间轴中点到达 100%，随后保持不动](./assets/motion-stroke.svg)

- 移动播放头后改百分比即可添加下一个关键帧。将 **Duration** 延长至末帧之后即可产生停留。按空格预览。

- 选顶层画框，打开 **Export → Animated**，指定格式和帧率。**GIF** 另有 **Loop** 选项。点 **Export** 下载结果。
