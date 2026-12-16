---
name: figma-section-returns
title: "原型分区导航与滚动状态记忆"
description: "用分区作为跳转目标，返回上次访问的画框，并独立控制滚动位置恢复。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [分区, 原型导航, 保留滚动位置, 状态记忆]
sources:
  - title: "Use sections in prototyping"
    url: "https://help.figma.com/hc/en-us/articles/16194160540567-Use-sections-in-prototyping"
  - title: "Organize your canvas with sections"
    url: "https://help.figma.com/hc/en-us/articles/9771500257687-Organize-your-canvas-with-sections"
  - title: "Preserve scroll position in prototypes"
    url: "https://help.figma.com/hc/en-us/articles/360051747774-Preserve-scroll-position-in-prototypes"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 原型分区导航与滚动状态记忆

**Section** 记住区域内最后访问的画框。滚动位置由画框或可滚动图层记录。

- 按 **Shift+S** 框住相关顶层画框。也可将分区拖至已有画框上方，将它们纳入分区。

- 在 **Prototype**（**Shift+E**）中拖线到分区边界。选择 **Navigate to**，检查目标显示的是分区名。

- 直连画框会固定前往该画框。连接分区会恢复区内上次访问的位置。**Back** 按历史返回，可能停在中间画面。

![指向分区的连线返回区内最后激活的画框](./assets/section-returns.svg)

- 顶层画框同名或使用相同前缀加 **/** 可共享滚动状态。嵌套滚动层需名称与父级路径同时匹配。用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Rename selection** 给顶层画框统一添加名称前缀。

- 跳转连线的 **Interaction → State → Reset scroll position** 会重置已保存的滚动位置，取消勾选即可保留。
