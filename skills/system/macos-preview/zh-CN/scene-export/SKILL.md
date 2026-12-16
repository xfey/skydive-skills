---
name: macos-preview-scene-export
title: "USDZ 打包与相机视角导出"
description: "在 macOS 27 中导出场景包、图像序列、影片或空间照片。"
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS 27"
category: system
lang: zh-CN
os: [macos]
tags: ["压缩纹理", "导出帧序列", "QuickTime 影片"]
sources:
  - title: "导出 3D 文件 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw1gxwpz8/mac"
  - title: "查看 3D 文件 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw11474/mac"
---

# USDZ 打包与相机视角导出

在 macOS 27 中导出场景包、图像序列、影片或空间照片。

1. `文件 > 导出 > 格式` → **USDZ** 将场景和资源打包。可分别勾选**压缩纹理**和**压缩几何体**以缩小文件。

2. 文本编码选 **USDA**，二进制编码选 **USDC**。将 USDZ 导出为 USD 会生成包含场景与纹理等外部资源的文件夹。

3. 渲染前选取`显示 > 相机`，选择所需相机。“预览”导出当前相机视角。用**光线追踪器**时可选取**质量**预置。

![USDZ · 打包  /  图像 · 帧序列  /  影片 · 帧范围](./assets/diagram.svg)

4. 静态图用`文件 > 导出` → **图像**。勾选**导出帧序列**并输入**起始帧**和**结束帧**可逐帧生成独立文件。

5. 仅含动画的源文件提供 **QuickTime 影片**。勾选**自定义帧范围**可仅导出时间线的一段。

6. 要生成空间照片，在当前视角用`标记 > 相机`添加**标准**或**沉浸**相机。选中边栏中的新相机，导出为 HEIC。
