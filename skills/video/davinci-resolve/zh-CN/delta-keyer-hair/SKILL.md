---
name: davinci-resolve-delta-keyer-hair
title: "Delta 键控器的阈值、垃圾蒙版与实色蒙版"
description: "分别用垃圾蒙版和实色蒙版清理绿幕杂物与主体破洞，保留半透明发丝。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: [Fusion, Delta 键控器, 绿幕, 垃圾蒙版, 发丝]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 18 视觉特效指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-18-Fusion-Visual-Effects.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 109 · Matte Nodes"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# Delta 键控器的阈值、垃圾蒙版与实色蒙版

阈值影响整个键。**垃圾蒙版** 将多余区域设为透明，**实色蒙版** 在局部恢复不透明度，保留细边的灰阶。

1. 按 **Shift+5** 到 `Fusion` 选绿幕 `MediaIn1`，按 **Shift+Space** 添加 `Delta Keyer`（Delta 键控器）。将 `Background Color`（背景色）吸管拖到主体旁有代表性的绿色，按 **1** 查看键控结果。
2. 检视器显示 Alpha 通道。在 `Matte > Threshold`（蒙版阈值）中提高低阈值至背景变黑，再降低高阈值至躯干变白。发丝周围保留灰阶。

![黑底、白色主体与半透明灰色发丝](./assets/matte.svg)

3. 用 `Polygon`（多边形）圈住需要去除的区域。按住 **Option**（Windows **Alt**）把输出拖到键控器，选 `Garbage Matte`（垃圾蒙版）。靠近主体时逐帧调整形状。
4. 另画一个覆盖主体内部破洞的蒙版，接到 `Solid Matte`（实色蒙版）。整段保持在轮廓以内，检视器切回 RGB。
5. 将键控结果接 `Merge`（合并）的绿色前景口，新背景接黄色背景口，合并结果接 `MediaOut1`。交替换上深浅背景检查残边。

![垃圾蒙版排除支架，实色蒙版填补小孔](./assets/masks.svg)
