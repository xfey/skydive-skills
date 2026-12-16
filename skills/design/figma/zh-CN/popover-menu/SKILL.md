---
name: figma-popover-menu
title: "浮层手动定位与弹出区域边界"
description: "对齐浮层与触发控件，保持替换位置，并确定外部点击的判定范围。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [气泡菜单, 手动定位, 二级菜单, 浮层]
sources:
  - title: "Create overlays in your prototypes"
    url: "https://help.figma.com/hc/en-us/articles/360039818254-Create-overlays-in-your-prototypes"
  - title: "Prototype actions"
    url: "https://help.figma.com/hc/en-us/articles/360040035874-Prototype-actions"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 浮层手动定位与弹出区域边界

**Manual** 相对来源画框定位浮层。浮层画框边界决定哪些点击属于外部点击。

- 让浮层画框包住内容。高度可变时按 **Shift+A** 并选 **Hug contents**。透明内边距也在浮层边界内。也可用快捷操作 **Cmd+K**（Windows **Ctrl+K**）搜 **Add auto layout**。

- 按 **Shift+E** 打开 **Prototype**。从触发层连到浮层，选 **Open overlay → Manual**，在来源画框上拖动预览定位。

- 对齐对应边缘并预留间距。向下弹出且右对齐时，两者右边缘对齐，浮层顶部位于触发层底边下方。

![等宽浮层替换后保持右边缘对齐](./assets/popover-menu.svg)

- **Close when clicking outside** 与 **Add background behind overlay** 可独立设置。关闭背景遮罩可保持底层亮度。

- **Swap overlay** 沿用原位置，不写入历史。返回上一层浮层要反向连接 **Swap overlay**。**Back** 会返回前一个画面。
