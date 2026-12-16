---
name: gimp-transform-3d
title: "3D 变换的相机、深度与轴向"
description: "通过灭点和局部坐标轴让平面图层产生透视旋转。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["3D 变换", "灭点", "旋转中心", "投影平面", "几何变换"]
sources:
  - title: "GIMP 3.0 — 3D Transform"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-transform-3d.html"
  - title: "GIMP 3.0 — Transform Tools"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tools-transform.html"
---

# 3D 变换的相机、深度与轴向

工具投影一个平面，不能生成背面和厚度。

`工具 > 变换工具 > 3D 变换`，快捷键 **Shift+W**

1. 选中图层，在相机控件中定位灭点。改变灭点会改变观察方向。
2. 用位置控件调整 X、Y 偏移。沿 Z 调深度可改变投影大小。
3. 绕 X 或 Y 旋转产生透视缩短，绕 Z 在平面内旋转。精调前先定位轴心。

![灭点 · 旋转中心 · 投影平面](./assets/diagram.svg)

4. 启用局部坐标系可相对倾斜后的图层移动。约束轴向可只改一个方向。
5. 对照网格查看投影四角，设置裁切以保留所需范围，按 **Enter**。
