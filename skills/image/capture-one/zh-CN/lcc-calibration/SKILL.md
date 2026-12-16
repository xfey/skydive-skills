---
name: capture-one-lcc-calibration
title: "LCC 参考帧、镜头偏色与灰尘映射"
description: "镜头偏色校准用覆盖镜头的半透明白板测量全画面的色偏和照度差异。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["镜头偏色校准", "均匀光照", "除尘", "LCC", "Lens Cast Calibration", "Uniform Light", "Dust Removal"]
sources:
  - title: "Correct an image with the LCC tool"
    url: "https://support.captureone.com/hc/en-us/articles/360002581397-Correct-an-image-with-the-LCC-tool"
  - title: "Creating an LCC reference image"
    url: "https://support.captureone.com/hc/en-us/articles/360002581657-Creating-an-LCC-reference-image"
  - title: "Removing sensor dust with an LCC profile"
    url: "https://support.captureone.com/hc/en-us/articles/360002584138-Removing-sensor-dust-with-an-LCC-profile"
  - title: "Applying LCC correction adjustments"
    url: "https://support.captureone.com/hc/en-us/articles/360002584518-Applying-LCC-correction-adjustments"
  - title: "Making manual adjustments in the LCC panel"
    url: "https://support.captureone.com/hc/en-us/articles/360002581737-Making-manual-adjustments-in-the-LCC-panel"
---

# LCC 参考帧、镜头偏色与灰尘映射

镜头偏色校准用覆盖镜头的半透明白板测量全画面的色偏和照度差异。

1. 保持光圈、焦点、焦距和移轴量不变。用 LCC 白板盖满镜头前端。通过快门时间或 ISO 增加约两挡曝光，避免参考帧溢出。

2. 选中该 RAW，打开 **LCC > … > 创建 LCC 选项**。按需开启广角优化，勾选**包括除尘信息**记录感光元件尘点。

![校准白板 (光圈不变) · LCC 配置文件 (补偿偏色与暗角) · 应用 LCC (相同拍摄条件)](./assets/controls.svg)

3. 点**创建 LCC**。同时选中带 LCC 标记的缩略图和对应照片，选**调整 > 应用 LCC**。改变移轴量后需另拍参考帧。

4. 分别启用偏色和除尘校正。调**均匀光照**可保留部分自然暗角。选项不可用可能表示配置文件中缺少该项数据。
