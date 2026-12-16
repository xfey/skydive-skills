---
name: affinity-designer-origin-bounds
title: "变换原点与选择框方向"
description: "指定外部枢轴，让缩放手柄在对象、页面与网格方向之间切换。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["变换原点", "基本框", "常规边界", "循环选择框"]
sources:
  - title: "Affinity Designer 2 · 旋转和切变对象"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ObjectControl/rotateShear.html"
  - title: "Affinity Designer 2 · 选择对象"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ObjectControl/select.html"
  - title: "Affinity Designer 2 · 等轴测和轴测网格"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/DesignAids/grids_axonometric.html"
  - title: "Affinity Designer 2 · 键盘快捷方式"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# 变换原点与选择框方向

指定外部枢轴，让缩放手柄在对象、页面与网格方向之间切换。

1. 用**移动工具 (V)** 打开**启用变换原点**。将原点拖到边缘、另一对象的节点或外部枢轴。用角手柄旋转，按住 **Shift** 以 15° 为步长旋转。

2. **变换**面板使用此原点，手动选锚点则覆盖它。双击原点使其回到中心。绕对象外的枢轴旋转会同时改变对象位置。

![变换原点与选择框方向 · 变换原点 · 基本框 · 常规边界](./assets/controls.svg)

3. 按 **.** 或选择**选择 > 循环选择框**。**基本框**随变换转动，**常规边界**与页面对齐，**平面边界**跟随当前轴测平面。

4. 用**选择 > 设置选择框**，按 **⌘.**（**Ctrl+.**），再次选中时仍沿用该方向。轮换选择框只改变可用的缩放轴，图稿位置保持不变。
