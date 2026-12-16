---
name: figma-interactive-switch
title: "可交互开关组件与跨屏状态保留"
description: "用 Change to 串联开关变体，在页面跳转时选择沿用当前状态或恢复画布初始值。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [交互组件, 开关, 变体切换, 智能动画, 原型状态, Change to]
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

# 可交互开关组件与跨屏状态保留

把交互连在主组件的变体上。拖进设置页的每个实例都能独立开关。

1. 在名为 **Switch** 的普通画框中放入 **20 × 20** 的圆形滑块 **Thumb**，设 **X 2、Y 2**。画框尺寸 **44 × 24**，圆角 **12**。按 **Option+Cmd+K**（Windows **Ctrl+Alt+K**）创建组件。也可按 **Cmd+K**（Windows **Ctrl+K**）在快捷操作搜 `Create component`。
2. 点 `Add variant` 添加变体。将 `Property 1` 改名为 **State**，两个值分别设为 **Off** 和 **On**。给 On 换底色，滑块移到 **X 22**。两个 Thumb 保持同名同层级。

![开关两端均保留两像素内边距](./assets/geometry.svg)

3. 在 `Prototype` 中从 **Off** 变体的连接点拖到 **On**。设为 `On click > Change to`，动画选 **Smart animate**，缓动 **Ease out**，时长 **150 ms**。用相同参数从 **On** 连回 **Off**。
4. 从 `Assets` 拖一个实例进页面，按 **Cmd+D**（Windows **Ctrl+D**）复制整页。另选「下一步」按钮，用 `On click > Navigate to` 跳转到副本。
5. 点 `Present`，打开开关再跳转。两页中实例同名且父层路径一致，状态就会延续。若要打开一份全新表单，在跳转交互上勾选 `Reset component state`，目标页会恢复画布上的初始状态。

![双向变体连线和页面跳转后保留或重置状态的结果](./assets/connections.svg)
