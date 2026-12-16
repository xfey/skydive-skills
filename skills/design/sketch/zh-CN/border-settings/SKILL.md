---
name: sketch-border-settings
title: "描边位置、虚线与箭头"
description: "控制描边占位、单边线、转角连接及线段端点方向。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["描边", "虚线", "间隔", "箭头", "端帽"]
sources:
  - title: "Borders"
    url: "https://www.sketch.com/docs/components-and-styles/styling/borders/"
  - title: "Vector editing"
    url: "https://www.sketch.com/docs/designing/vector-editing/"
---

# 描边位置、虚线与箭头

在 **Inspector → Style → Borders** 加一行，设粗细并打开位置菜单。开放路径仅支持 **Center**。

- 宽 100 点的矩形加 4 点描边，**Inside** 外宽仍为 100，**Center** 为 104，**Outside** 为 108。

- 矩形、框架或图片用边选择菜单 → **Custom** 单独设边。将路径改成非矩形后会恢复整圈描边。

![相同粗细的描边分别位于参考轮廓内、正中和外侧](./assets/border-settings.svg)

- 点 **Borders** 设置图标。端帽选 **Butt**、**Round** 或 **Projecting**，转角选 **Miter**、**Round** 或 **Bevel**。

- **Dash** 设实线段长，**Gap** 设间隔，清空后跟随 Dash。**Center on corners** 按转角调整间隔。圆端帽配 Dash 0 和正 Gap 可画点线。

- 选线条，在 **Points** 两个菜单分别设起点和终点箭头。用 **Layer → Path → Reverse Order** 交换首尾。
