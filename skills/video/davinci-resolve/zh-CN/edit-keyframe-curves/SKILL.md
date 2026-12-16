---
name: davinci-resolve-edit-keyframe-curves
title: "剪辑页关键帧面板与贝塞尔曲线时序"
description: "筛选动画参数，移动成组关键帧，在保持端点值时调整加速度。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["关键帧", "曲线编辑器", "变换", "缓动"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 1108–1120"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=1108"
---

# 剪辑页关键帧面板与贝塞尔曲线时序

关键帧编辑器用于对齐变化时间。曲线编辑器同时显示参数值与斜率，斜率表示变化速率。

1. 按 **Shift+4** 到剪辑页，选片段。在运动起点点击 `检查器 > 视频 > 变换 > 缩放` 旁的菱形。移动播放头再改缩放，生成第二帧。

2. 打开时间线上方的 `关键帧`。在参数选项菜单选择仅显示有关键帧的参数，展开变换可分别看到缩放与位置。

3. 拖分组菱形同步移动同一时刻的关键帧。拖子项菱形只调整单个参数。曲线编辑器开启时按 **Cmd+←/→**（Windows **Ctrl+←/→**）微调所选帧位置。

![相同端点之间的线性斜率与缓动切线](./assets/diagram.svg)

4. 在曲线编辑器选点，选 `线性` 保持匀速，或选 `缓入缓出` 逐渐加速和减速。

5. 拉长水平手柄可延长低速段。手柄把曲线拉过端点值时，即使关键帧数值正确，中途也会越界。
