---
name: after-effects-clone-clean-frame
title: "仿制图章：取样时间、对齐与描边持续时间"
description: "固定取样帧或让源时间随素材推进，限制绘画描边的生效区间。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["仿制图章", "锁定源时间", "绘画", "修补"]
sources:
  - title: "使用 After Effects 的画笔、仿制图章和橡皮擦绘画工具"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/drawing-painting-and-paths/paint-tools-and-paint-strokes/paint-tools-brush-clone-stamp.html"
  - title: "星美男 AE 公开课 • 146 仿制图章、画笔、橡皮擦"
    url: "https://www.lookae.com/xmn-ae/"
---

# 仿制图章：取样时间、对齐与描边持续时间

机位与背景静止时，可直接借用遮挡出现前同一位置的像素。

1. 双击素材打开 **图层** 面板，打开 `窗口 > 绘画` 和 `窗口 > 画笔`，选 **仿制图章工具**。

2. 把 **持续时间** 设为 **自定义**，输入遮挡长度，例如 **8 帧**。开启 **对齐** 和 **锁定源时间**，源选当前素材层。

![固定取样时间、干净源帧、遮挡、修补结果](./assets/diagram.svg)

3. 移到最后一张干净帧。按住 **Option**（Windows **Alt**）单击修补区中心取样，查看绘画面板的 **源时间**。

4. 来到受损第一帧，将画笔放在相同坐标，用仿制源叠加对齐边缘。用软边笔刷分几次短刷覆盖遮挡。

5. 遮挡提前结束时展开图层的 **绘画**，修短各描边时间条。若补丁需要跟随视频逐帧变化，再取消锁定，调整 **源时间偏移**。
