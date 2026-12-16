---
name: photoshop-fabric-displacement-map
title: "置换滤镜与灰度置换贴图"
description: "用灰度 PSD 控制水平与垂直位移，设置贴图适配方式与边界取样。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [置换, 置换贴图, 布料, 样机, 智能滤镜]
sources:
  - title: "在桌面版 Photoshop 中应用扭曲和风格化滤镜 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/effects-filters/artistic-stylize-filters/apply-distortion-and-stylize-filters.html"
  - title: "Best way to make displacement maps in Photoshop, wrap anything around any surface - PhotoshopCAFE"
    url: "https://photoshopcafe.com/best-way-to-make-displacement-maps-in-photoshop-wrap-anything-around-any-surface/"
---

# 置换滤镜与灰度置换贴图

8 位贴图中，灰度 **128** 不产生位移。较暗和较亮的值使取样向相反方向移动。单通道贴图同时控制两个方向。

1. 用 `图像 > 复制` 复制纹理，拼合副本，选 `图像 > 模式 > 灰度` 和 **8 位/通道**。尺寸与待滤镜处理的区域一致。
2. 用 **色阶** 把无需位移的区域调到 **128**。用 `滤镜 > 模糊 > 高斯模糊` 滤去细碎噪点，保留大轮廓。将贴图存为拼合的 **PSD**。
3. 用 `文件 > 置入嵌入对象` 置入同尺寸图稿。选 `滤镜 > 扭曲 > 置换`。**水平比例** 和 **垂直比例** 可从 **5–10** 试起，设 0 停用该轴，负值反转方向。

![置换原理，平面印花，柔化的褶皱图，置换后的印花](./assets/diagram.svg)

4. **伸展以适合** 把贴图缩放到滤镜作用范围，**拼贴** 按原尺寸重复。**重复边缘像素** 延伸边界，**折回** 从对边取样。
5. 确认并选择 PSD。双击 **智能滤镜** 下的 **置换** 可改比例或重新载入修改过的贴图。轮廓撕裂时减小比例。

![竖向褶皱，贴图模糊，水平比例，垂直比例](./assets/settings.svg)

![布料印花插画前后对比](./assets/before-after.png)
