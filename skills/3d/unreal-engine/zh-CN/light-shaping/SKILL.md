---
name: unreal-engine-light-shaping
title: "矩形光源形状、光照通道与光源函数"
description: "控制发光面尺寸、受光对象与投射强度遮罩。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["光照", "Rect Light", "Lighting Channels", "Light Function"]
sources:
  - title: "Epic Games · 虚幻引擎中的矩形光源"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/rectangular-area-lights-in-unreal-engine?application_version=5.5"
  - title: "Epic Games · 使用虚幻引擎光照通道"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/using-lighting-channels-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 在虚幻引擎中使用光源函数"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/using-light-functions-in-unreal-engine?application_version=5.6"
---

# 矩形光源形状、光照通道与光源函数

**放置Actor → 光源 → 矩形光源 → 细节**

控制发光面尺寸、受光对象与投射强度遮罩。

- 沿局部Y轴设置**源宽度**，沿局部Z轴设置**源高度**，控制发光面与反射形状。**衰减半径**限制作用距离。阴影表现取决于阴影方法。

- 调整**挡光板角度**与**挡光板长度**限制侧向溢光，旋转光源对准发光面。

- 在光源和受光图元的**光照通道**中至少启用一个共同通道。两者默认通道0，若仅使用通道1则取消0。

![矩形 / 尺寸 · 通道 / 交集 · 函数 / 遮罩](./assets/controls.svg)

- 通道主要过滤不透明几何体上的动态直接光。间接反弹光仍可能照到其他表面。

- 要投射遮罩，将材质域设为**光源函数**，接入自发光，在支持的非静态光源上指定**光源函数材质**。调节光源函数缩放与淡出距离。
