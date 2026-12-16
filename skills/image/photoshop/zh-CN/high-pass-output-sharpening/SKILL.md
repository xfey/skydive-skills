---
name: photoshop-high-pass-output-sharpening
title: "输出锐化的高反差保留与智能锐化"
description: "按最终像素尺寸确定锐化半径，调节边缘反差，用蒙版保护平滑区域。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [高反差保留, 智能锐化, 输出锐化, 叠加]
sources:
  - title: "在 Photoshop 中使用智能锐化滤镜锐化图像 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/effects-filters/smart-filters/sharpen-controls-with-smart-sharpen.html"
  - title: "Best photo sharpening tricks in Photoshop, STOP ruining your photos. - PhotoshopCAFE"
    url: "https://photoshopcafe.com/best-photo-sharpening-tricks-photoshop-stop-ruining-photos/"
  - title: "锐化教程，高反差与锐化的关系 - 模糊锐化 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2018/146993.html"
  - title: "锐化效果，做好锐化是如何提升照片品质的 - 模糊锐化 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2017/145006.html"
---

# 输出锐化的高反差保留与智能锐化

缩放到输出尺寸后再定半径。半径控制边缘宽度，单位为输出像素。图层不透明度或数量控制对比强度。

1. 拼合文档副本，按 **Option+Cmd+I**（Windows **Alt+Ctrl+I**）打开 `图像 > 图像大小` 调到交付尺寸。按 **Cmd+1**（Windows **Ctrl+1**）以 **100%** 查看，再按 **Cmd+J**（Windows **Ctrl+J**）复制输出层。
2. 用 **高反差保留** 时，按 **Shift+Cmd+U**（Windows **Shift+Ctrl+U**）将副本去色，转为智能对象。选 `滤镜 > 其它 > 高反差保留`，1600 px 图先试 **0.7–1.2 px**。
3. 灰底上刚出现轮廓、还看不到大片明暗时停下。混合模式设 **叠加**，**不透明度 40–70%**。

![边缘亮度剖面，原始过渡，窄幅增强，光晕过宽](./assets/diagram.svg)

4. 也可只在底图上另复制一层彩色图。选 `滤镜 > 锐化 > 智能锐化`，设 **移去 > 镜头模糊、数量 80%、半径 0.6 px、减少杂色 10%**。
5. 按住 **Option**（Windows **Alt**）单击 **添加图层蒙版** 隐藏锐化副本。用白笔刷出目标边缘。光晕太宽时减小半径，对比过强时降低不透明度。

![输出宽度 1600 px，高反差保留，智能锐化，图层蒙版](./assets/settings.svg)

![边缘锐化插画前后对比](./assets/before-after.png)
