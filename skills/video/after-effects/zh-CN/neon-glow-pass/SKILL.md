---
name: after-effects-neon-glow-pass
title: "发光与 Optical Glow：高光筛选和光晕合成"
description: "分离光晕层，协调半径和强度，并用可选插件调节高光衰减。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["发光", "Optical Glow", "高光衰减", "叠加合成"]
sources:
  - title: "After Effects 中的风格化效果"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/stylize-effects.html"
  - title: "School of Motion • Tutorial: Make a Better Glow in After Effects"
    url: "https://schoolofmotion.com/blog/glows-after-effects"
  - title: "Maxon • Optical Glow"
    url: "https://help.maxon.net/rg/en-us/Content/html/02-optical-glow.html"
---

# 发光与 Optical Glow：高光筛选和光晕合成

发光可按颜色或 Alpha 选择像素。阈值限制参与发光的像素，半径控制扩散距离，强度控制亮度。

1. 在 `文件 > 项目设置 > 颜色` 选 **16 或 32 位/通道**。按 **Cmd+D**（Windows **Ctrl+D**）复制源层，以便单独控制光晕。边缘留出扩散空间。

2. 上层加 `效果 > 风格化 > 发光`。设 **发光依据 > 颜色通道、发光阈值 55%、发光半径 10、发光强度 0.8**。

![光线扩散、亮芯、近处辉光、外围光晕](./assets/diagram.svg)

3. 将 **与原始图像合成** 和 **发光操作** 都设为 **无**，图层混合模式选 **相加**。复制光晕层，改为 **半径 65、强度 0.3**。背景发灰时先减弱宽光晕。

4. 使用 Maxon 可选插件 **Optical Glow** 时，先复制未经处理的源层。在 **效果和预设** 搜 `Optical Glow`，按素材设 **My Footage Is**，用 **Glow Only 100%** 和图层 **相加** 模式。

5. 提高 **Highlights Only** 排除暗部，配合调节 **Size** 与 **Amount**。亮芯发白时提高 **Highlight Rolloff**。

![仅亮芯  /  亮芯与光晕](./assets/preview.png)
