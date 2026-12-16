---
name: figma-blend-isolation
title: "混合模式与父组隔离（Pass through / Normal）"
description: "分别设置图层、单项填充与效果的混合模式，通过父级限制混合范围。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [混合模式, 正片叠底, 穿透, 混合隔离]
sources:
  - title: "Apply blend modes to layers, fills, and effects"
    url: "https://help.figma.com/hc/en-us/articles/360040667874-Apply-blend-modes-to-layers-fills-and-effects"
  - title: "Update fills using the color picker"
    url: "https://help.figma.com/hc/en-us/articles/360041003774-Update-fills-using-the-color-picker"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 混合模式与父组隔离（Pass through / Normal）

图层混合模式决定如何与下方像素混色，父组决定混色能影响到哪一层。

- **Appearance → Apply blend mode** 作用于整层。**Multiply** 与下层混合使颜色变暗，**Screen** 使颜色变亮。

- 仅调整某一项时，点 **Fill** 或 **Stroke** 对应色块，选 **Apply blend mode**。单个效果使用其设置内的混合控件。

- 选参与混合的图层，按 **Cmd+G**（Windows **Ctrl+G**）成组。父组设 **Pass through** 时，子层可与组外下方内容混合。也可用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Group selection** 成组。

![同一正片叠底层在穿透与正常模式下的组外混合差异](./assets/blend-isolation.svg)

- 父组设 **Normal** 时先在组内合成，再按合成结果的不透明度覆盖外部背景。

- 隔离只改变混合范围。要隐藏越界像素，可用蒙版或画框的 **Clip content**。
