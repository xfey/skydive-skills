---
name: after-effects-managed-rec709
title: "Adobe 色彩管理：sRGB 输入与 Rec. 709 输出"
description: "分别指定素材解释、工作空间、监视器预览与交付配置。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["色彩管理", "Rec. 709", "sRGB", "输出色彩空间"]
sources:
  - title: "在 After Effects 中管理颜色"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/adjust-colors/color-management/color-management.html"
  - title: "在 After Effects CC 中进行渲染和导出的基础知识"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/render-and-export/basics-of-rendering-and-exporting/basics-rendering-exporting.html"
---

# Adobe 色彩管理：sRGB 输入与 Rec. 709 输出

把网页图形放进 SDR 成片时，先明确输入像素的色彩空间，再指定输出目标。

1. 在 `文件 > 项目设置 > 颜色` 选择 **Adobe Color 管理** 引擎。将 **工作色彩空间** 设为交付配置，例如 **Rec.709 Gamma 2.4**。

2. 在 **项目** 选未嵌入配置的图形，打开 `文件 > 解释素材 > 主要 > 颜色`。已知来源是 sRGB 时，将 **覆盖媒体色彩空间** 指定为 **sRGB IEC61966-2.1**。

![色彩管理、输入配置、工作空间、交付](./assets/diagram.svg)

3. 正确标记的素材沿用检测到的输入空间。彩色图稿关闭 **保留 RGB**，使像素值转换到工作空间。

4. 激活查看器，选 `视图 > 使用显示色彩管理`。预览变换使用显示器配置文件，成片不会嵌入这层显示变换。

5. 在 **渲染队列** 点 **输出模块** 链接，切到 **颜色**，把 **输出色彩空间** 设为交付要求的 Rec. 709 配置。调整层上不要再套同一转换 LUT。
