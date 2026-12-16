---
name: after-effects-slit-scan-time-map
title: "时间置换：亮度映射与时间采样"
description: "将灰度值映射到过去帧和未来帧，控制时间采样分辨率。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["时间置换", "狭缝扫描", "渐变", "时间映射"]
sources:
  - title: "在 After Effects 中使用时间效果"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/time-effects.html"
  - title: "在 After Effects 中生成效果"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/generate-effects.html"
---

# 时间置换：亮度映射与时间采样

时间置换用另一帧相同坐标的像素替换当前像素。渐变方向决定取样时间在画面中的变化方向。

1. 源素材首尾各预留至少等于最大移位时间的长度。若运动来自图层变换，先预合成并移入所有属性。

2. 在全画幅纯色层加 `效果 > 生成 > 梯度渐变`，做上黑下白的线性渐变。按 **Shift+Cmd+C**（Windows **Shift+Ctrl+C**）预合成，把所有属性移入。

![纵向时间图、黑 • −6 帧、灰 • 0、白 • +6 帧](./assets/diagram.svg)

3. 隐藏渐变层。给运动镜头加 `效果 > 时间 > 时间置换`，在 **时间置换图层** 选渐变预合成。

4. **最大移位时间** 控制两个方向的取样跨度。**24 帧/秒** 下设为 **0.25 秒**，黑色读前六帧，白色读后六帧，中灰读取当前帧。**时间分辨率** 通常不超过源帧率。

5. 交换渐变两端颜色可反转时间方向。在控制图预合成内用 **曲线** 调整非线性采样。效果应用后再裁去首尾预留帧。

![同一时刻  /  逐行改变采样时间](./assets/preview.png)
