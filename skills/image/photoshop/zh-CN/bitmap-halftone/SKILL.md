---
name: photoshop-bitmap-halftone
title: "位图模式的半调网屏频率、角度与网点形状"
description: "设定网线、角度和输出分辨率，制作一位网点版并转回可编辑预览。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [位图, 半调网屏, 丝网印刷, 网点, 网线]
sources:
  - title: "在 Photoshop 中将图像转换为位图模式 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/adjust-color/color-modes/convert-an-image-to-bitmap-mode.html"
  - title: "在 Photoshop 中将位图模式转换为灰度模式 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/adjust-color/color-modes/convert-a-bitmap-mode-image-to-grayscale-mode.html"
---

# 位图模式的半调网屏频率、角度与网点形状

网格间距的像素数约为 **输出分辨率（ppi）÷ 网线频率（lpi）**。**600 ppi** 配 **50 lpi** 时每格约 **12 像素**。先与印厂确认加网方式，避免二次加网。

1. 在拼合副本上用 `图像 > 图像大小` 设最终印刷尺寸，选 `图像 > 模式 > 灰度`，再选 **8 位/通道**。
2. 按 **Cmd+L**（Windows **Ctrl+L**）打开 **色阶**。转换前调整中间调输入，控制网点覆盖率。选 `图像 > 模式 > 位图`。

![油墨覆盖，亮部，中间调，暗部](./assets/diagram.svg)

3. 在 **使用** 中选 **半调网屏**。输出分辨率固定时，**频率** 越高网点越细。**角度** 控制网格方向，**形状** 控制网点轮廓。单色可试 **45°、圆形**。
4. 在 **100%** 下看网点。直接存一位 TIFF，避免再次缩放。副本选 `图像 > 模式 > 灰度`，**大小比率 1**，保留点阵供上色。

![半调网屏，输出，频率，网格间距](./assets/settings.svg)

![半调网屏插画前后对比](./assets/before-after.png)
