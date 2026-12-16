---
name: lightroom-classic-panorama-merge
title: "全景图与 HDR 全景图的投影控制"
description: "全景合并将重叠画面投影到同一画布，提供三种不规则边界处理方式。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["全景图", "HDR 全景图", "边界变形", "填充边缘"]
sources:
  - title: "在 Lightroom Classic 中创建全景图和 HDR 全景图"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/panorama.html"
  - title: "Keyboard shortcuts for Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/introduction-to-lightroom-classic/keyboard-shortcuts.html"
---

# 全景图与 HDR 全景图的投影控制

选中相互重叠的照片，按 **Control+M**（Windows **Ctrl+M**）打开**照片 > 照片合并 > 全景图**。包围曝光组改选**照片 > 照片合并 > HDR 全景图**。

1. HDR 要求每个视角的照片连续，每组张数与曝光偏移模式相同，如 **−2、0、+2 EV**。不完整的组移出选择或另行处理。

2. 宽幅或多排用**球面**，宽幅且需保持垂直线用**圆柱**，视角较窄且要保持直线用**透视**。

![球面 · 圆柱 · 透视](./assets/controls.svg)

3. **边界变形**（0–100）把边缘向矩形拉伸，留意边缘比例。**填充边缘**补出缺口，**自动裁剪**直接切去空白。

4. 查看拼缝是否有视差或移动重影。勾选**创建堆叠**并点**合并**。生成的全景 DNG 可继续在修改照片模块裁剪与调整色调。
