---
name: sketchup-environments
title: "环境旋转、反射与太阳位置"
description: "分别调整背景显示、反射亮度和阴影方向。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["环境", "HDRI", "天空穹顶", "反射"]
sources:
  - title: "SketchUp · Adding an Environment to a Model"
    url: "https://help.sketchup.com/zh-cn/sketchup/adding-environment-to-models"
  - title: "SketchUp · Face Styles"
    url: "https://help.sketchup.com/zh-cn/face-style"
  - title: "SketchUp · Editing Materials"
    url: "https://help.sketchup.com/zh-cn/sketchup/editing-materials"
---

# 环境旋转、反射与太阳位置

**窗口 → 环境**（Windows **窗口 → 默认面板 → 环境**，2025 起）在**选择**页单击缩略图应用环境。切至**逼真材质**观察光照响应。

- 可用 HDR 或 OpenEXR 格式的 360° 高动态范围全景图创建自定义环境。全景图呈现从单一视点看到的远处环境。

- 在**编辑**中调整**旋转角度**，使光照和反射中的参照物围绕模型转动，相机保持原位。

![天空穹顶  ·  背景 · 太阳方向与投影](./assets/controls.svg)

- 取消**将环境用作天空穹顶**可隐藏全景背景并保留光照。**将环境用于反射**控制反射光中是否出现环境。

- 用**天空穹顶曝光**调整背景亮度，用**反射曝光**调整反射亮度。每次只调一项，借同一材质区分效果。

- **设置太阳位置**会开启阴影。将太阳标记放到预览中的主光源处，地理日照分析则使用位置和日期时间决定的太阳方向。
