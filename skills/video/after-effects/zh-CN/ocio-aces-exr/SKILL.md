---
name: after-effects-ocio-aces-exr
title: "OpenColorIO：ACEScg EXR 输入、监看与输出"
description: "应用 OCIO 配置，解释线性素材，分别设置显示变换和 EXR 输出。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["OpenColorIO", "ACEScg", "EXR", "显示变换"]
sources:
  - title: "OpenColorIO 和 ACES 色彩管理"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/adjust-colors/opencolorio-and-aces-color-management/opencolorio-aces-color-management.html"
  - title: "在 After Effects CC 中进行渲染和导出的基础知识"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/render-and-export/basics-of-rendering-and-exporting/basics-rendering-exporting.html"
---

# OpenColorIO：ACEScg EXR 输入、监看与输出

OCIO 将输入颜色转换到工作色彩空间。逐项确认源素材的原色和传递函数，单凭 EXR 扩展名无法判断。

1. 选 `文件 > 项目设置 > 颜色`，设为 **每通道 32 位**，选 **颜色引擎 > OCIO 色彩管理**。指定制作使用的 **OCIO 配置**，也可加载 **自定义 OCIO 配置**。

2. 设 **工作色彩空间 > ACEScg**。在 **显示色彩空间** 选择配置中适合监视器的视图。名称随配置而异。

![场景线性流程、输入、显示预览、线性 EXR](./assets/diagram.svg)

3. 在 **项目** 面板按住 **Control** 单击素材（Windows **右击**）。在 **解释素材 > 主要 > 颜色 > 覆盖媒体色彩空间** 中，为确认使用 ACEScg 的图像指定 ACEScg，为实拍素材选择相应的摄像机输入变换。法线等数据使用配置中的原始数据空间。

4. 用 **合成** 查看器底部的显示菜单切换预览。避免再在图层上叠一次显示变换。

5. 按 **Cmd+M**（Windows **Ctrl+M**）加入 **渲染队列**。选 **输出模块 > 格式 > OpenEXR 序列** 和 **颜色 > 输出色彩空间 > ACEScg**。把一帧按 ACEScg 导回，在同一视图下对照。
