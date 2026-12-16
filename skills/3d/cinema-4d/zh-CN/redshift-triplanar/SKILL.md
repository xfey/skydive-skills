---
name: cinema-4d-redshift-triplanar
title: "三平面投射的轴向、混合与参考空间"
description: "无需 UV 接缝即可投射纹理，并可决定投射是否跟随对象运动与形变。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["三平面", "Redshift", "世界", "对象", "参考"]
sources:
  - title: "Redshift · Tri Planar"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Tri+Planar.html"
  - title: "Redshift · Texture Sampler"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Texture+Sampler.html"
  - title: "Redshift · Maxon Noise"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Maxon+Noise.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 三平面投射的轴向、混合与参考空间

无需 UV 接缝即可投射纹理，并可决定投射是否跟随对象运动与形变。

- 在**节点编辑器**按 **C** 添加 Tri Planar。开启各轴使用相同图像，将纹理接到 Image X。方向性贴图可关闭此项，分别连接 X、Y、Z。

- 用混合量设置过渡宽度，用混合曲线调整轮廓。混合过窄会显出换轴边界，过宽则细纹可能出现重影。

![世界 (固定在场景中) · 对象 (跟随变换) · 参考 (跟随形变)](./assets/controls.svg)

- 缩放表示每单位平铺次数。世界空间以米为单位时，缩放 2 即每米重复两次。世界投射固定，对象会穿过纹理。

- 刚性运动和实例选对象空间。有参考姿态坐标的变形网格选参考空间。投射结果可接基础颜色或标量蒙版。
