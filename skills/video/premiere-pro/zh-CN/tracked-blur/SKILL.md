---
name: premiere-pro-tracked-blur
title: "跟踪移动铭牌并在遮挡处修正局部模糊"
description: "把椭圆蒙版分配给高斯模糊，从清晰帧双向跟踪，在遮挡前后纠正漂移。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["高斯模糊", "蒙版跟踪", "羽化", "遮挡"]
sources:
  - title: "在 Premiere 中创建蒙版 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/work-with-masks/create-masks-using-shapes.html"
  - title: "在 Premiere 中将效果应用于现有未分配的遮罩"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/work-with-masks/apply-effects-to-existing-unassigned-masks.html"
  - title: "在 Premiere Pro 中调整蒙版属性 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/work-with-masks/adjust-mask-properties.html"
  - title: "在 Premiere 中跟踪蒙版 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/work-with-masks/track-masks.html"
---

# 跟踪移动铭牌并在遮挡处修正局部模糊

铭牌横穿画面，中间短暂被手遮住。从铭牌完整露出的一帧开始跟踪。

1. 按 **Shift+7** 搜索**高斯模糊**并应用到剪辑。按 **Shift+5** 选中效果，在 100% 视图加大模糊直到字形连成一片。
2. 长按工具栏的**对象蒙版工具**，选**椭圆蒙版工具**。在**节目监视器**框住铭牌。若蒙版落入**未分配的蒙版**，把它拖到高斯模糊效果上。

![只对铭牌应用模糊](./assets/before-after.png)

3. 1080p 可先试**扩展 +10 像素、羽化 6 像素**，不透明度保持 100%。柔边要落在文字外面。
4. 在**效果控件**选**向前和向后跟踪所选蒙版**。手进入前停止自动跟踪，用单帧跟踪按钮接近遮挡处。
5. 在遮挡前最后一帧校准椭圆。移到手离开后的首个清晰帧，重新摆好蒙版，继续向前跟踪。逐帧检查两处关键帧间的插值路径，偏离处补点。

![遮挡前后各校准一次](./assets/mask-track.svg)
