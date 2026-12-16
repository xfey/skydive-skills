---
name: after-effects-shared-track-mattes
title: "用一张 Alpha 或亮度轨道遮罩衔接两段视频"
description: "让两层素材共用一个动态遮罩，反转其中一层，在文字或灰度纹理内外切换画面。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: [轨道遮罩, Alpha 遮罩, 亮度遮罩, 反转, 转场]
sources:
  - title: "轨道遮罩和移动遮罩"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-transparency-and-compositing/work-with-track-mattes-and-traveling-mattes/track-mattes-and-traveling-mattes.html"
  - title: "School of Motion • How To Use Track Mattes in After Effects"
    url: "https://schoolofmotion.com/blog/how-to-use-track-mattes-in-after-effects"
---

# 用一张 Alpha 或亮度轨道遮罩衔接两段视频

用透明底的实心文字把 A 片段装进字形。要让转场跟随明暗变化，换用黑白纹理。

1. 在时间轴中从上到下放置 **标题、A、B**。按 **F4** 显示 **模式**，也可右击列标题选择 `列 > 模式`。
2. 从 **A 层的轨道遮罩** 列拖动关联器到 **标题**，或从列表选它。设为 **Alpha 遮罩**。保持标题层的视频开关关闭，透明度信息仍会作用于 A。
3. 在 **B** 层选同一个来源，点 **反转** 切换为 **Alpha 反转遮罩**。遮罩源无需紧挨素材层。给标题的 **缩放（S）** 设置动画，两侧边界会同步移动。

![隐藏的标题层同时控制正常和反转的两层素材](./assets/routing.svg)

4. 做纹理转场时，两层都改用同一张铺满画面的灰度图，将 **Alpha/亮度** 切到 **亮度**，保留 B 的反转。白处显示 A，黑处显示 B。若用 Alpha 模式，不透明的纯黑图也会让 A 全部显示。

![Alpha 读取透明度，亮度遮罩读取黑白灰](./assets/channels.svg)

5. 若底片不透明且边缘有羽化，取消 B 的遮罩，让 B 完整垫在 A 下。两层各有 50% 不透明度时，用正常模式叠加的总不透明度只有 **75%**。
