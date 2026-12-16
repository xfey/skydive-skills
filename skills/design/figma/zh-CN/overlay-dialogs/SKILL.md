---
name: figma-overlay-dialogs
title: "原型浮层的打开、替换与关闭"
description: "设置浮层过渡、背景遮罩与关闭方式，保持底层画框不变。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [模态弹窗, 侧抽屉, 浮层, 替换浮层]
sources:
  - title: "Create overlays in your prototypes"
    url: "https://help.figma.com/hc/en-us/articles/360039818254-Create-overlays-in-your-prototypes"
  - title: "Prototype actions"
    url: "https://help.figma.com/hc/en-us/articles/360040035874-Prototype-actions"
  - title: "Prototype animations"
    url: "https://help.figma.com/hc/en-us/articles/360040522373-Prototype-animations"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 原型浮层的打开、替换与关闭

**Open overlay** 在当前画面上方显示目标画框。**Swap overlay** 在原位替换当前浮层。

- 若目标是多个散层，先用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Frame selection** 将它们包成画框。按 **Shift+E** 打开 **Prototype**，从触发层连到独立画框。选 **On click → Open overlay**，指定目标与位置。

- **Animation** 控制过渡类型、方向、缓动与时长。居中模态框可用 **Dissolve**，边缘抽屉可用朝内的 **Move in**。

- **Add background behind overlay** 设置背景遮罩颜色和不透明度。开启 **Close when clicking outside** 可点击外部关闭。关闭控件绑定 **Close overlay**。

![替换浮层时保留位置和遮罩，前景内容改变](./assets/overlay-dialogs.svg)

- 从当前浮层内的触发层连到替换画框，选 **Swap overlay**。可另设过渡动画，替换后的浮层沿用原位置。

- 在 **Prototype** 中点蓝色浮层图标编辑共用设置。同一浮层的多条进入连线共用这组设置。
