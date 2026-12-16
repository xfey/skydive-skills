---
name: figma-interactive-switch
title: "交互变体、Change to 与跨画框状态保留"
description: "连接同一组件集内的变体，控制跨画框跳转时沿用或重置实例状态。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [交互组件, 状态保留, 变体切换, 智能动画, 原型状态, Change to]
sources:
  - title: "Create interactive components with variants"
    url: "https://help.figma.com/hc/en-us/articles/360061175334-Create-interactive-components-with-variants"
  - title: "Design an interactive button component"
    url: "https://help.figma.com/hc/en-us/articles/20953528101783-Design-an-interactive-button-component"
  - title: "Smart animate layers between frames"
    url: "https://help.figma.com/hc/en-us/articles/360039818874-Smart-animate-layers-between-frames"
  - title: "State management for prototypes"
    url: "https://help.figma.com/hc/en-us/articles/14397859494295-State-management-for-prototypes"
---

# 交互变体、Change to 与跨画框状态保留

交互定义在主组件集的变体上。播放时，各实例可独立切换状态。

- 按 **Option+Cmd+K**（Windows **Ctrl+Alt+K**）或在快捷操作 **Cmd+K**（Windows **Ctrl+K**）搜 **Create component**。点 **Add variant**，把 **Property 1** 改为 **State**，分别指定不同值。

- **Smart animate** 根据子层名称和路径匹配对象。在目标变体改位置或填充，子层保持同名。

![两个变体状态中的同名图层使用不同的 X 坐标](./assets/geometry.svg)

- **Prototype → On click → Change to** 的目标是同一集合的另一变体。双向切换需再建反向连线。可选 **Instant** 或设置 **Smart animate** 的缓动与时长。

- **Navigate to** 可跨画框传递状态。使用同一组件的实例，保留匹配的名称和父层路径。在 **Prototype** 悬停检查匹配。

- 在跳转交互上开启 **Reset component state**，按目标画框中配置的初始状态显示。关闭后允许匹配实例共享状态。

![Change to 控制局部状态，跳转交互控制是否重置](./assets/connections.svg)
