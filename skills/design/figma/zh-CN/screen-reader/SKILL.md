---
name: figma-screen-reader
title: "原型无障碍语义与屏幕阅读顺序"
description: "将图层名称与交互动作映射为无障碍语义，控制键盘遍历顺序。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [无障碍, 屏幕阅读器, 朗读顺序, 原型测试]
sources:
  - title: "Accessible prototypes in Figma"
    url: "https://help.figma.com/hc/en-us/articles/7810391964695-Accessible-prototypes-in-Figma"
  - title: "Prototype actions"
    url: "https://help.figma.com/hc/en-us/articles/360040035874-Prototype-actions"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 原型无障碍语义与屏幕阅读顺序

在桌面浏览器或客户端使用 macOS 的 VoiceOver 或 Windows 的 NVDA、JAWS。移动端原型没有此模式。

- 顶层画框、组件和实例用图层名称作为分区标签。带图片填充的形状使用图层名称作为替代文字。用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Rename selection** 将默认图层名称改为图片内容描述。

- 在 **Prototype**（**Shift+E**）中，**On click** 配合 **Navigate to** 或 **Open link** 读作链接。其他点击动作如 **Open overlay** 读作按钮。

- 开启屏幕阅读器并用 **Present** 播放。按 **Tab** 聚焦 **Skip to content**，再按 **Enter** 启用无障碍模式。

![图片名称用作替代文字，点击动作决定控件角色](./assets/screen-reader.svg)

- 按 **Tab** 遍历交互控件。普通画框在 **Layers** 调整异常顺序。自动布局则按横向或纵向的排列次序遍历。

- 重新播放同一路径。要退出，在 **Options → Accessibility settings** 切换 **Adapt content for screen readers**。
