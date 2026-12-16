---
name: davinci-resolve-planar-screen-replacement
title: "平面跟踪器的透视解算、遮挡蒙版与四角定位"
description: "依据刚性纹理跟踪运动，排除遮挡对分析的干扰，并用四个角点定位替换图像。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: [Fusion, 平面跟踪器, 四角定位, 屏幕替换]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 18 视觉特效指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-18-Fusion-Visual-Effects.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 119 · Tracking Nodes"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
  - title: "Kei Yeung · 达芬奇 Fusion 平面跟踪贴图抠像"
    url: "https://www.youtube.com/watch?v=KFJX7utmt_Y"
---

# 平面跟踪器的透视解算、遮挡蒙版与四角定位

跟踪多边形选定用于运动解算的纹理。四角定位决定参考帧上替换图像的位置。先将图像裁成平面未经透视变形时的宽高比。

1. 按 **Shift+5** 到 `Fusion`，选 `MediaIn1`，按 **Shift+Space** 添加 `Planar Tracker`（平面跟踪器），按 **1** 查看。在四角可见的清晰帧点击 `Reference Time > Set`（设置参考时间）。
2. 用 `Track`（跟踪）模式，`Motion Type`（运动类型）选 `Perspective`（透视）。框住同一平面上的固定纹理，避开反光与变化区域。发生遮挡时，将动画多边形接到白色 `Occlusion Mask`（遮挡蒙版）输入。
3. 依次点 `Track to End`（跟踪到结尾）、`Go`（回参考帧）、`Track to Start`（跟踪到开头）。切到 `Steady`（稳定）预览。纹理滑动时先重画区域并重新跟踪。

![跟踪带纹理的边框，定位屏幕内侧四角](./assets/plane.svg)

4. 回参考帧，将 `Operation Mode`（操作模式）改为 `Corner Pin`（四角定位）。从 `媒体池` 拖入新片段，将 `MediaIn2` 接到绿色 `Corner Pin 1`，`Merge Mode`（合并模式）选 `FG over BG`。
5. 拖动四角对齐目标平面的四角。白色蒙版只排除跟踪数据。要恢复前景遮挡物，用 `Merge`（合并）把原片叠回结果上方，蓝口接前景动画蒙版。

![原片接橙口，替换画面接绿口，结果送至媒体输出](./assets/pin.svg)

![四角定位替换屏幕前后示意](./assets/insert.png)
