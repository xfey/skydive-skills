---
name: figma-curved-label
title: "路径文字与基线定位"
description: "把可编辑文字附着到矢量轮廓，调整沿线位置及与原形状之间的距离。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [路径文字, 环形排版, 基线, 弧形文字]
sources:
  - title: "Create an orange illustration using transforms, effects, and text on a path"
    url: "https://help.figma.com/hc/en-us/articles/32588834922391-Create-an-orange-illustration-using-transforms-effects-and-text-on-a-path"
  - title: "Explore text properties"
    url: "https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 路径文字与基线定位

路径文字以所选轮廓为基线，并继承原路径的填充与效果。

- 若需保留原形状显示，用 **Cmd+D**（Windows **Ctrl+D**）复制一份路径作为文字载体。

- 同心路径可按 **K** 缩放副本，再按 **V** 切回移动工具。径向距离等于直径差的一半。同时选中两条路径，在快捷操作 **Cmd+K**（Windows **Ctrl+K**）依次搜 **Align horizontal centers** 和 **Align vertical centers**。

- 选 **Text**（**T**），悬停在轮廓上直到出现路径文字光标，点击输入文字。

![同心路径让可见轮廓与文字基线保持间距](./assets/curved-label.svg)

- 在 **Typography** 调字重、字号和字距。检查文字层继承的 **Fill** 和 **Effects**。

- 沿曲线拖动文字手柄改变整段文字位置。更换字体或修改文字后，按新的占宽重新定位。
