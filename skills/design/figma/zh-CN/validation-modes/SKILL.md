---
name: figma-validation-modes
title: "混合类型变量绑定与局部模式覆盖"
description: "用同一集合模式联动颜色、文字与显隐，同时让同级实例保持独立。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [表单校验, 布尔变量, 字符串变量, 错误提示]
sources:
  - title: "Apply variables to designs"
    url: "https://help.figma.com/hc/en-us/articles/15343107263511-Apply-variables-to-designs"
  - title: "Modes for variables"
    url: "https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables"
  - title: "Create and manage variables and collections"
    url: "https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections"
  - title: "3 reasons to use variables for validation styling (instead of variants)"
    url: "https://www.alicepackarddesign.com/blog/reasons-to-use-variables-for-validation-styling"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 混合类型变量绑定与局部模式覆盖

模式会同时选取一整列不同类型的值。集合需支持多模式。

- 通过 **Variables → More options → Create collection** 新建集合，添加 **Color**、**String** 和 **Boolean** 变量。点 **New variable mode** 添加第二列。

- 各模式分别填写颜色、文字与显隐值。用于校验状态时，隐藏提示用 **false**，显示提示用 **true**。

- 在 **Stroke → Libraries** 绑定颜色，在 **Text → Apply variable** 绑定字符串。两个绑定层放在同一父框内。

![同一模式改变描边颜色并显示绑定的文字层](./assets/validation-modes.svg)

- 右击 **Appearance** 中的显隐图标，选布尔变量。自动布局中隐藏子层会释放占位，父层用 **Hug contents** 随之收缩。选中共同父层后，按 **Shift+A** 或用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Add auto layout** 添加自动布局。

- 在最近的共同父层用 **Appearance → Apply variable mode** 指定模式，子层保留 **Auto**。同级画框可用不同模式解析同一集合。
