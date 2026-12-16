---
name: figma-compare-changes
title: "开发模式的版本对比与代码差异"
description: "通过 Compare changes、Overlay 与 Compare code 查看图层增删和代码变化。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [对比更改, 开发模式, 叠加对比, 版本历史]
sources:
  - title: "Compare changes in Dev Mode"
    url: "https://help.figma.com/hc/en-us/articles/15023193382935-Compare-changes-in-Dev-Mode"
  - title: "Dev Mode statuses and notifications"
    url: "https://help.figma.com/hc/en-us/articles/26781702258583-Dev-Mode-statuses-and-notifications"
  - title: "Dev Mode focus view"
    url: "https://help.figma.com/hc/en-us/articles/23919923330455-Dev-Mode-focus-view"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 开发模式的版本对比与代码差异

用支持开发模式的付费方案。选顶层画框才能按时间线对比历史版本。

- 按 **Shift+D**，选顶层画框，打开 **Inspect → Compare changes**。从 **Version history** 选历史版本。直接比较两个组件时，按住 **Shift** 点选两者。在设计模式下，用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Show version history** 查看整个文件的版本时间线。

- 在 **Layers** 区分 **Added**、**Deleted** 和 **Edited**。点一条 Edited 记录，让两边同时定位到对应图层。

- 先用 **Side by side** 看结构，再切 **Overlay**，将当前画框透明度滑到 **50%** 左右，观察细微错位。

![叠加边缘显示 8 px 偏移，CSS 对比确认间距变化](./assets/compare-changes.svg)

- **Compare code** 显示选中修改层的代码差异。选择语言和单位后，可比较 CSS 的 **gap** 与 **padding** 等属性。

- 支持 **Changed** 状态时，设计师可点 **Ready for dev**，填写原因后点 **Done with changes**。只修改已绑定变量的值可能不会触发状态变化。
