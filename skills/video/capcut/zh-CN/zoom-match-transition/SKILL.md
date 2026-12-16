---
name: capcut-zoom-match-transition
title: "缩放匹配转场与位置对齐"
description: "用半透明参考帧对齐两段素材，通过缩放和位置关键帧延续推拉方向。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [缩放转场, 匹配剪辑, 推近, 位置, 不透明度]
sources:
  - title: "CapCut PC | Smooth Zoom Transitions Tutorial · ShadyEditZ"
    url: "https://www.youtube.com/watch?v=glAiTOz9f4E"
  - title: "剪映無縫轉場三種實用技巧‖電腦版剪教學10‖一步步教你如何製作無縫轉場的效果‖曡化轉場‖蒙版+關鍵幀轉場‖不透明度+關鍵幀轉場‖鏡面蒙版轉場‖教學影片‖剪輯軟體‖ · 鑫創知識庫"
    url: "https://www.youtube.com/watch?v=5RGju1O6BiE"
  - title: "How to Add Keyframes in CapCut PC (2025) – Complete Guide"
    url: "https://www.capcut.com/resource/how-to-add-keyframes-in-capcut"
---

# 缩放匹配转场与位置对齐

以共同特征在画布上的大小和中心为准。**缩放** 百分比相对各自素材计算，切点两侧的数值可以不同。

1. 以 B 首帧为零。A 打开 `画面 > 基础 > 位置大小`，在 **−7、−4、−1 帧** 给 **缩放** 设 **100%、108%、140%**。同帧调 **位置** 稳住构图锚点。

2. 在 A 副本末帧点 **定格**，让静帧的裁剪、位置和缩放与 A 末帧一致。放到 B 开头上方，在 `混合 > 不透明度` 设 **50%**。

![两镜缩放百分比在匹配帧处重新起算](./assets/curve.svg)

3. 在 B 首帧调 **位置** 对齐锚点。连续推近时，让目标略大于参考轮廓。给缩放和位置都打点，再移除参考层。

4. 若 B 起始为 **110%**，第 **3 帧** 设 **133%**，第 **6 帧** 设 **138%**。等间隔内增幅减小，推近逐渐放慢。漂移时校正同帧的位置点。
