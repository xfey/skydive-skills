---
name: lightroom-classic-detail-sharpening
title: "锐化蒙版与手动减少杂色"
description: "细节面板分别处理边缘锐化、明度颗粒与彩色杂点，支持修饰键预览。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["锐化", "蒙版", "半径", "减少杂色"]
sources:
  - title: "如何在 Lightroom Classic 中修饰照片"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/retouch-photos.html"
  - title: "增强原始图像中的细微之处"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/enhance-details.html"
---

# 锐化蒙版与手动减少杂色

在**修改照片 > 细节**按 **Cmd+Option+0**（Windows **Ctrl+Alt+0**）以 100% 查看纹理。预览同时包含平滑区和清晰边缘。若使用 AI 降噪，先完成降噪。

1. **锐化 > 数量**（0–150）增加边缘反差。按住 **Option**（Windows **Alt**）拖动查看灰度预览。Raw 可从 40 左右起调。
2. **半径**（0.5–3.0）控制边缘宽度。细密纹理可试 0.7–1.0。提高**细节**会增强高频纹理，也可能放大颗粒。

![数量 · 40 · 半径 · 1.0 · 蒙版 · 75](./assets/controls.svg)

3. 按住 **Option**（Windows **Alt**）拖**蒙版**。白色接受锐化，黑色受保护。0 时全白，向 100 提高直到平滑区变黑。
4. 在**手动减少杂色**中提高**明度**压亮度颗粒，用**颜色**压彩色斑点。谨慎提高各自的细节值以保留纹理与彩色细边。

![蒙版 · 0 · 蒙版 · 85](./assets/comparison.png)
