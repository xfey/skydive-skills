---
name: davinci-resolve-steady-clone-paint
title: "稳定后克隆修掉移动平面上的跟踪标记"
description: "先稳定纹理平面，克隆相邻像素，再反转稳定变换恢复运动。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: [Fusion, 绘制, 克隆, 平面跟踪, 擦除]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 18 视觉特效指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-18-Fusion-Visual-Effects.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 81 · Paint, pp. 1713–1718"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# 稳定后克隆修掉移动平面上的跟踪标记

适合移动招牌上的胶带痕迹。取样处应与目标处纹理接近、受光一致。

1. 在 `Fusion` 选 `MediaIn1`，按 **Shift+Space** 添加 `Planar Tracker`（平面跟踪器）。在清晰帧按 `Set`，框选胶带附近固定纹理，运动类型选 `Perspective`（透视）。
2. 依次点 `Track to End`、`Go`、`Track to Start` 完成双向跟踪。将操作模式改为 `Steady`（稳定）。按 **1** 查看，拖动播放头，标记应停在固定指针下方。
3. 在跟踪器后插入 `Paint`（绘制）。检视器选 `Stroke`（画笔），`检查器 > Apply Controls`（应用控制）选 `Clone`（克隆）。用比标记稍宽的软笔刷。

![从稳定后的招牌同一亮度区域偏移取样](./assets/sample.svg)

4. 按住 **Option**（Windows **Alt**）点击胶带旁干净的纹理，再用短笔画覆盖。出现明显重复纹理时换到另一侧重新取样。
5. 选已跟踪的节点按 **Cmd+C**（Windows **Ctrl+C**），选中 Paint 按 **Cmd+V**（Windows **Ctrl+V**），将副本接到 Paint 和 `MediaOut1` 之间。只在副本上启用 `Invert Steady Transform`（反转稳定变换）。检查首尾是否露出空边。

![一正一反两份跟踪数据包住绘制节点](./assets/steady.svg)
