---
name: cinema-4d-redshift-dome-portal
title: "穹顶光 HDRI 朝向与入口光方向"
description: "通过旋转定位环境高光，并从指定开口采样外部环境。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Redshift", "穹顶光", "水平旋转", "入口光"]
sources:
  - title: "Redshift · C4D Dome Light"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/C4D_Dome+Light.html"
  - title: "Redshift · C4D Portal Light"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/C4D_Portal+Light.html"
  - title: "Redshift · Color Management - OCIO ACES"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Color+Management+-+OCIO+ACES.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 穹顶光 HDRI 朝向与入口光方向

通过旋转定位环境高光，并从指定开口采样外部环境。

- 用 **⇧C → 穹顶光**，在纹理栏加载经纬展开的 HDR 或 EXR。匹配图像线性色彩空间。颜色与纹理相乘，白色可保持原色。

- 转动水平角可同步移动亮区方向与反射细节。曝光 −1 EV 使照明减半。关闭背景可隐藏可见穹顶并保留照明。

![穹顶光 (HDRI) · 水平旋转 (旋转环境) · 入口光 (+Z 朝内)](./assets/controls.svg)

- 环境光通过开口照入时，可按开口设置**入口光**的 X、Y 尺寸，局部 **+Z** 指向室内。自定义环境可指定环境材质。

- 入口光着色会乘到入射光上。入口透明度控制摄像机、反射与折射射线看到的开口外观。可在渲染视图分开观察两者。
