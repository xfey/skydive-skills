---
name: affinity-photo-selection-brush-flood
title: "选取画笔与整体选择的边界控制"
description: "用边缘吸附、颜色容差和邻近关系控制像素选取范围。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["整体选择工具", "容差", "选取画笔", "邻近", "关闭邻近"]
sources:
  - title: "Affinity Photo 2 · 选取画笔工具"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Tools/tools_selectionBrush.html"
  - title: "Affinity Photo 2 · 整体选择工具"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Tools/tools_floodSelect.html"
  - title: "Affinity Photo 2 · 键盘快捷方式"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# 选取画笔与整体选择的边界控制

用边缘吸附、颜色容差和邻近关系控制像素选取范围。

1. 用 **W** 切换到 **选取画笔工具**。在 **添加** 模式下沿区域内部绘制。勾选 **吸附到边缘** 使选区扩展至对比边界。靠近窄缝时用 **[** 缩小 **宽度**。

2. 用 **扣减** 收回越界区域。**所有图层** 按合成结果取样，**柔化边缘** 可在进一步优化前平滑边界。

![选取画笔与整体选择的边界控制 · 选取画笔 · 邻近 · 关闭邻近](./assets/controls.svg)

3. 切换到 **整体选择工具** 并指定 **源**。从取样点拖动调整 **容差**，数值越大允许的色差越大。关闭 **邻近** 可包含分离的匹配区域。

4. 使用整体选择时，**⇧ 拖动**（**Shift+拖动**）添加，**⌥ 拖动**（**Alt+拖动**）扣减。**交叉** 只保留重叠部分。用 **⌘D**（**Ctrl+D**）取消选择。
