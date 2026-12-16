---
name: figma-radial-repeat
title: "径向重复与可编辑变换组"
description: "在 Figma Draw 调整重复数量与间距，将实时变换展开为独立图层。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [Figma Draw, 径向重复, 变换, 间距]
sources:
  - title: "Create patterns with transforms"
    url: "https://help.figma.com/hc/en-us/articles/31440427042839-Create-patterns-with-transforms"
  - title: "Create an orange illustration using transforms, effects, and text on a path"
    url: "https://help.figma.com/hc/en-us/articles/32588834922391-Create-an-orange-illustration-using-transforms-effects-and-text-on-a-path"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 径向重复与可编辑变换组

变换组保留原始图层，修改源层会同步更新所有重复项。

- 切换工具栏到 **Draw**，选择要重复的层或组。多层需作为一个单元时，先按 **Cmd+G**（Windows **Ctrl+G**）成组。也可用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Group selection** 将源图层合为一组。

- 选 **Additional transform modifier → Radial repeat**。若需沿单轴重复，改选 **Linear repeat**。

- 打开变换设置。**Count** 控制重复数量，**Gap** 调间距。完整一圈的角度间隔为 **360° ÷ Count**。

![变换展开为独立层之前，可编辑源层同步所有重复项](./assets/radial-repeat.svg)

- 在 **Layers** 展开组，编辑源层。只需显示一次的对象放在变换组外。

- 用 **Cmd+D**（Windows **Ctrl+D**）保留可编辑副本。执行 **Apply transforms to selection** 生成独立图层后，可分别调整各项。
