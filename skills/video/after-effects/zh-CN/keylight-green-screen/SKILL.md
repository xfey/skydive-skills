---
name: after-effects-keylight-green-screen
title: "用 Keylight 抠绿幕并保留发丝"
description: "通过屏幕遮罩分离前景，用抠像清除器修复压缩边缘，再单独去除绿色反光。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: [Keylight, 绿幕抠像, 屏幕遮罩, 抠像清除器, 高级溢出抑制器]
sources:
  - title: "After Effects 中的抠像效果"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animate-in-after-effects/work-with-keying-effects/keying-effects.html"
  - title: "School of Motion • Green Screen Editing in After Effects"
    url: "https://schoolofmotion.com/blog/free-easy-green-screen-editing-how-to-make-transparent-backgrounds-after-effects"
  - title: "Video Copilot • Advanced Soft Keying"
    url: "https://www.videocopilot.net/tutorials/advanced_soft_keying/"
---

# 用 Keylight 抠绿幕并保留发丝

把新背景放在绿幕素材下方。在绿幕层上画宽松的蒙版，排除灯架和亮度不均的幕布边缘，为人物动作留出空间。

1. 打开 `窗口 > 效果和预设`，搜索 **Keylight**，应用 **Keylight + 抠像清除器 + 高级溢出抑制器** 动画预设。取色时保持最后一个效果关闭。
2. 在 **Keylight (1.2)** 中点 **Screen Colour** 吸管，在靠近人物的均匀绿色处取样，避开发丝和阴影。把 **View** 切到 **Screen Matte** 查看遮罩。
3. 展开 **Screen Matte**。从 **0** 逐渐调高 **Clip Black**，让背景杂点消失。从 **100** 逐渐调低 **Clip White**，让实体区域变白。保留发丝和运动模糊处的灰阶。

![屏幕遮罩对照，背景噪点、保留细边和发丝被裁掉](./assets/matte.png)

4. 把 **View** 切回 **Intermediate Result**，让后续效果处理边缘和溢色。开关 **抠像清除器** 对比发丝。若硬朗的衣领变软，减小附加边缘半径。
5. 边缘仍有绿色反光时再开启 **高级溢出抑制器**。分别垫上浅色和深色背景检查。若两种背景下发丝都消失，适当调低 **Clip Black**。

![Keylight 生成遮罩，抠像清除器还原细节，高级溢出抑制器校正偏色](./assets/pipeline.svg)
