---
name: capture-one-moire-grain
title: "局部去摩尔纹与胶片颗粒尺寸"
description: "摩尔纹校正抑制伪纹。胶片颗粒则独立于原有感光元件噪声，加入可控随机纹理。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["摩尔纹", "图案", "胶片颗粒", "粒度", "Moiré", "Pattern", "Film Grain", "Granularity"]
sources:
  - title: "Reducing Moiré"
    url: "https://support.captureone.com/hc/en-us/articles/360002615798-Reducing-Moir%C3%A9"
  - title: "The Film Grain tool overview"
    url: "https://support.captureone.com/hc/en-us/articles/360002616398-The-Film-Grain-tool-overview"
  - title: "Overview of Layers and Masks"
    url: "https://support.captureone.com/hc/en-us/articles/360002601658-Overview-of-Layers-and-Masks"
---

# 局部去摩尔纹与胶片颗粒尺寸

摩尔纹校正抑制伪纹。胶片颗粒则独立于原有感光元件噪声，加入可控随机纹理。

1. 按 100% 找到细线上的重复彩带。在**图层与蒙版**建调整图层，按 **B** 只涂受影响处。

2. 在**摩尔纹**中小幅增加**数量**，按干扰纹宽度调**图案**。真实细条纹开始消失时回调两项。

![摩尔纹 (周期干扰) · 细颗粒 (固定尺寸) · 粒度 (颗粒变粗)](./assets/controls.svg)

3. 整体加纹理时选图像底层，再选**胶片颗粒 > 类型**。用**影响**调颗粒反差，**粒度**调尺寸。

4. **细颗粒**会锁定粒度。需调尺寸时换其他类型。缩放导出时，用配方校样以 100% 查看最终纹理。
