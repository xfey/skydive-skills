---
name: unreal-engine-ui-scaling
title: "DPI缩放曲线与Common UI样式"
description: "全局缩放视口布局并在控件间复用样式定义。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["蓝图界面", "DPI Scaling", "Common UI", "CommonButtonStyle"]
sources:
  - title: "Epic Games · 在虚幻引擎中为不同设备缩放UI"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/scaling-ui-for-different-devices-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 在虚幻引擎中利用Common UI工具制作高级多平台用户界面"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/overview-of-advanced-multiplatform-user-interfaces-with-common-ui-for-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎Common UI快速指南"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/common-ui-quickstart-guide-for-unreal-engine?application_version=5.6"
---

# DPI缩放曲线与Common UI样式

**项目设置 → 引擎 → 用户界面 → DPI缩放**

全局缩放视口布局并在控件间复用样式定义。

- 选择 **DPI缩放规则**。最短边取视口较小尺寸，水平或垂直按固定轴求值。

- 编辑 **DPI曲线**，X为像素尺寸，Y为缩放。最短边规则下，(1080,1)让1920×1080在应用程序缩放前按原尺寸显示。

- 设计器用多个**屏幕尺寸**预设预览。锚点响应可用布局空间，缩放框还会缩放自身内容。

![DPI / 缩放曲线 · 样式 / 共享状态 · 控件 / 复用](./assets/controls.svg)

- 在插件启用 **Common UI**。要使用输入路由，在引擎 → 通用设置 → 游戏视口客户端类选择 **CommonGameViewportClient** 并重启。

- 创建继承 **CommonButtonStyle** 的蓝图类，编辑普通、悬停和按下笔刷，指定给CommonButtonBase控件的样式。用CommonTextStyle复用文字样式。
