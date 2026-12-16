---
name: premiere-pro-color-match-adjustment-layer
title: "用比较视图匹配机位，再用调整图层统一风格"
description: "用参考帧匹配反打镜头，将全场风格、单镜校正和字幕分层控制。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["颜色匹配", "比较视图", "调整图层", "Lumetri"]
sources:
  - title: "在 Premiere 中匹配镜头之间的颜色 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/add-color-effects/match-color-between-shots.html"
  - title: "Premiere 中的色彩校正工作流程 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/color-correction-fundamentals/color-correction-workflow.html"
  - title: "在 Premiere 中创建和编辑多个 Lumetri Color 效果 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/color-correction-fundamentals/create-and-edit-multiple-lumetri-color-effects.html"
  - title: "在 Premiere 中创建调整图层 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/apply-video-effects/create-adjustment-layers.html"
  - title: "How to Edit and Color Grade Multi-Camera Video Edits in Adobe Premiere Pro — Premiere Gal"
    url: "https://premieregal.com/blog/2020/1/28/how-to-color-grade-multi-camera-video-edits-in-adobe-premiere-pro"
---

# 用比较视图匹配机位，再用调整图层统一风格

以已校正的 A 机作参考。先匹配 B 机，再统一两机的对比度。

1. 停在 B 机并选中该剪辑。在**窗口 > Lumetri 颜色**的实例菜单选**添加 Lumetri 颜色效果**，在**节目监视器**打开**比较视图**。
2. 用左侧参考帧下方的滑块找到 A 机光照相近的帧，右侧保留 B 机。拖动垂直分隔线，对照同一面灰墙或人脸。

![匹配偏冷的反打镜头](./assets/before-after.png)

3. 在**色轮与匹配**中，人像启用**面部检测**，点**应用匹配**。查看色轮和饱和度，重新匹配会覆盖上一次匹配调整。
4. 选**文件 > 新建 > 调整图层**，沿用序列尺寸。在 V2 铺满 A、B 两镜，标题放在 V3，保持标题原色。
5. 给 V2 调整图层加 **Lumetri 颜色**，试**对比度 +10**。若只有 B 偏暗，回到 B 剪辑单独修正。场景切换处收住调整图层。

![标题放在统一调色层上方](./assets/stack.svg)
