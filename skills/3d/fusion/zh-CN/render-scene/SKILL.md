---
name: fusion-render-scene
title: "HDRI 照明、画布内预览与本地渲染"
description: "旋转环境光、设定相机构图，选择交互预览或固定尺寸渲染输出。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["场景设置", "HDRI", "画布内渲染", "本地渲染器"]
sources:
  - title: "Autodesk Fusion · 设置渲染中的光源、背景和相机"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Render/files/GUID-5646B2CB-0156-431C-B642-BCFEBEA5722B.htm"
  - title: "Autodesk Fusion · 画布内渲染"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Render/files/GUID-C8057393-A66F-4C42-9E57-5ABF97D7EA4E.htm"
  - title: "Autodesk Fusion · 本地渲染"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Render/files/GUID-AFA42779-F9EB-4586-9DC2-A658646C0294.htm"
  - title: "Autodesk Fusion · 本地渲染设置参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Render/files/RND-RENDER-LOCAL-REF.htm"
---

# HDRI 照明、画布内预览与本地渲染

打开**渲染 → 设置 → 场景设置**。选择库中的环境，或用**附着自定义环境**载入 HDR 或 EXR 光照图。

- **亮度**控制光源强度，**位置**可旋转模型周围的反射。把**背景**设为实体颜色可隐藏环境图并保留照明。

- 启用**地平面**显示阴影和反射。在**相机**中增大焦距可缩小视场，**曝光**改变成像亮度。

![场景与输出控制](./assets/controls.svg)

- **画布内渲染 → 画布内渲染**通过迭代逐渐细化当前视图。可暂停比较画面。改变视图会重新累积采样。

- 要按尺寸出图，选**渲染 → 渲染 → 渲染方式 → 本地渲染器**。设置自定义宽高、文件格式及**标准**或**最终**质量。
