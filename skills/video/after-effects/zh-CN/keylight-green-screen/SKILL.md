---
name: after-effects-keylight-green-screen
title: "Keylight 抠像：遮罩细化与溢色抑制"
description: "通过屏幕遮罩保留半透明边缘，分步清理细节和抑制溢色。"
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

# Keylight 抠像：遮罩细化与溢色抑制

用宽松蒙版排除无法取样的幕布区域，为运动边缘留足空间。在抠像层下方放置对比背景。

1. 打开 `窗口 > 效果和预设`，搜索 **Keylight**，应用 **Keylight + 抠像清除器 + 高级溢出抑制器** 动画预设。取色时保持最后一个效果关闭。

2. 在 **Keylight (1.2)** 中用 **Screen Colour** 吸管取主体附近光照均匀的绿幕或蓝幕颜色，避开边缘与阴影。将 **View** 切到 **Screen Matte**。

3. 展开 **Screen Matte**。从 **0** 开始调高 **Clip Black** 至背景变黑，从 **100** 开始调低 **Clip White** 至不透明区域变白。保留细节和运动模糊处的灰阶。

![屏幕遮罩对照，背景噪点、保留细边和发丝被裁掉](./assets/matte.png)

4. 将 **View** 切回 **Intermediate Result** 交给后续效果处理。开关 **抠像清除器** 对比边缘恢复效果，硬轮廓变软时减小附加边缘半径。

5. 若边缘残留幕布颜色，启用 **高级溢出抑制器**。分别垫浅色和深色背景，若两边都丢失细节，先降低 **Clip Black** 再调整溢色。

![Keylight 生成遮罩，抠像清除器还原细节，高级溢出抑制器校正偏色](./assets/pipeline.svg)
