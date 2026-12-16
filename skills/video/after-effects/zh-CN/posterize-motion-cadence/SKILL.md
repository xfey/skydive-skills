---
name: after-effects-posterize-motion-cadence
title: "色调分离时间：抽帧与嵌套帧速率"
description: "独立控制图层内容的更新频率，保留主合成及外层变换的原始帧率。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["色调分离时间", "抽帧", "一拍二", "定格动画"]
sources:
  - title: "在 After Effects 中使用时间效果"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/time-effects.html"
  - title: "After Effects 合成基础知识"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-compositions/composition-settings/composition-basics.html"
---

# 色调分离时间：抽帧与嵌套帧速率

色调分离时间按指定帧率采样图层。当合成帧率是采样帧率的整数倍时，各帧的保持时长一致。

1. 若运动由变换关键帧驱动，按 **Shift+Cmd+C**（Windows **Shift+Ctrl+C**）预合成，将需要抽帧的属性移入内层。素材内部已有运动时可直接加效果。

2. 嵌套图层保持 **折叠变换** 关闭。需要按完整帧率更新的变换放在外层。

![每秒输出 24 帧、每帧更新、一拍二、一拍三](./assets/diagram.svg)

3. 应用 `效果 > 时间 > 色调分离时间`。输出 **24 帧/秒** 时，设 **帧速率 12** 可让每张画面保持两帧，设 **8** 则保持三帧。

4. 按 **Page Down** 逐帧查看。内层采样内容保持不变时，外层 **位置（P）** 动画仍可逐帧更新。

5. 另一种做法是移除效果，内层合成改为 12 帧/秒，在其合成设置的 **高级** 勾选 **在嵌套时或在渲染队列中保留帧速率**。主合成仍为 24。
