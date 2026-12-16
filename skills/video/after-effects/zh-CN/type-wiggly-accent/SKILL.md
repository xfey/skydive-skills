---
name: after-effects-type-wiggly-accent
title: "摆动选择器：作用范围、频率与关联"
description: "用相交模式限定随机变化的字符范围，调节各字符运动的独立程度。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["摆动选择器", "相交", "文字抖动", "关联"]
sources:
  - title: "在 After Effects 中制作文本动画"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animating-text/text-animation/animating-text.html"
  - title: "School of Motion • Tutorial: Animating Type with Text Animators in After Effects"
    url: "https://schoolofmotion.com/blog/text-animators-after-effects"
---

# 摆动选择器：作用范围、频率与关联

范围选择器限定字符索引，排在下方的摆动选择器改变区间内各字符受动画制作器影响的程度。

1. 选 `文本 > 动画 > 位置`。设置一个或两个轴的位移，例如 **0, 12** 仅产生垂直运动。

2. 在 `范围选择器 1 > 高级` 选 **单位 > 索引**、**依据 > 字符**，设 **平滑度 0%**。例如 **开始 2、结束 5** 影响第 3 至第 5 个字符，空格也占一位。

![选择器叠加、开始 2 • 结束 5、相交、位置归零](./assets/diagram.svg)

3. 在同一动画制作器中选 `添加 > 选择器 > 摆动`。让它排在范围选择器下方，把 **模式** 改为 **相交**。

4. 设 **最小量 −100%、最大量 100%、摇摆/秒 4**。**关联 0%** 时各字独立跳动，**100%** 时整词一起起伏。

5. 用 6 帧把动画制作器的 **位置** 从 **0, 12** 降至 **0, 0**，让文字落回基线。只降频率可能让字停在半空。
