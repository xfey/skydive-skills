---
name: blender-cycles-agx-denoise
title: "Cycles 自适应采样、OpenImageDenoise 降噪与 AgX 输出"
description: "设定自适应噪波阈值与采样上限，选择降噪输入及显示或场景线性输出。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["Cycles", "AgX", "OpenImageDenoise", "采样", "色彩管理"]
sources:
  - title: "Blender 4.5 · 采样"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/cycles/render_settings/sampling.html"
  - title: "Blender 4.5 · 色彩管理"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/color_management.html"
  - title: "Blender 5.0 · 采样"
    url: "https://docs.blender.org/manual/zh-hans/5.0/render/cycles/render_settings/sampling.html"
  - title: "Blender Guru · 10 Easy Ways to Render Faster in Blender"
    url: "https://www.blenderguru.com/posts/10-easy-ways-to-render-faster-in-blender"
---

# Cycles 自适应采样、OpenImageDenoise 降噪与 AgX 输出

采样决定原始噪点，降噪处理采样结果，最后才做显示变换。

- 在`渲染属性 → 渲染引擎`选 **Cycles**。摄像机视图按 **Ctrl+B** 框选区域，保持分辨率和布光不变。

- 在 **采样 → 渲染** 启用 **噪波阈值 0.03**，设 **最大采样 256、最小采样 0**，让系统决定最小值。首次按 **F12** 前关闭渲染降噪。

- 自适应采样让干净的像素提前停止。将阈值降至 **0.01** 会降低允许的残留噪波。噪点区若已用完 256 次采样，试把上限提到 **512**。

![自适应采样 · 干净区域提前停止 · 阴影用尽采样上限](./assets/setup-sample.svg)

- 在采样的 **渲染 → 降噪** 选 **OpenImageDenoise**，通道用反照率与法向，**预过滤 → 精确**。按原尺寸查看细字，笔画发糊就增加原始采样。

- 在`色彩管理 → 查看变换`选 **AgX**，**曝光度** 从 **0** 起调。**+1** 会在显示映射前将线性值翻倍。确定曝光后再选 **风格效果**。

- 在摄像机视图按 **Ctrl+Option+B**（Windows **Ctrl+Alt+B**）清除区域，重新渲染。PNG 勾选按渲染结果保存以保留 AgX 外观，线性合成则输出 OpenEXR。

![输出路径 · 线性图像 · PNG · OpenEXR](./assets/result-net.svg)
