---
name: figma-prototype-flows
title: "原型流程起点、直达链接与键盘触发"
description: "设置多个流程入口，录入 Keyboard/Gamepad 触发键，分别复制起点链接。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [流程起点, 原型测试, 键盘交互, 演示模式]
sources:
  - title: "Create and manage prototype flows"
    url: "https://help.figma.com/hc/en-us/articles/360039823894-Create-and-manage-prototype-flows"
  - title: "Prototype triggers"
    url: "https://help.figma.com/hc/en-us/articles/360040035834-Prototype-triggers"
  - title: "Play your prototypes"
    url: "https://help.figma.com/hc/en-us/articles/360040318013-Play-your-prototypes"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 原型流程起点、直达链接与键盘触发

多个流程可共用目标画框。每个顶层画框最多有一个流程起点。

- 若起点是画布上的多个散层，可先选中它们，用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Frame selection** 创建画框。按 **Shift+E**。选顶层画框，点 **Flow starting point → +**。创建第一条连线时，Figma 也可能自动添加起点。

- 双击蓝色流程标签重命名。用 **Edit description** 补充说明。拖动起点图标可将入口移到另一画框。

- 添加交互，选择 **Keyboard/Gamepad**，按下单键或组合键。动作和目标可独立于点击触发器配置。

![不同流程起点可以连到同一目标](./assets/prototype-flows.svg)

- 点蓝色图标进行内联预览。在 **Present** 开启 Figma 快捷键后，按 **R** 重启当前流程。**Show hints on click** 控制热区提示。

- 悬停在 **Flow starting point** 旁点 **Copy link**，得到该入口的链接。取消选区后可在 **Flows** 查看全部起点。
