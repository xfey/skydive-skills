---
name: sketchup-geolocation
title: "添加位置、正北与场地环境"
description: "在地图上定位模型，选择平面影像或带高程的地形网格。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["添加位置", "正北偏移", "现场环境", "地形网格"]
sources:
  - title: "SketchUp · 查找和使用 Add Location（添加位置）"
    url: "https://help.sketchup.com/zh-cn/sketchup/add-location"
  - title: "SketchUp · 使用 Add Location（添加位置）进行地理定位"
    url: "https://help.sketchup.com/zh-cn/sketchup/add-location-sketchup-desktop-0"
  - title: "SketchUp · 使用 Add Location（添加位置）添加现场环境"
    url: "https://help.sketchup.com/zh-cn/site-context-add-location"
  - title: "SketchUp · 模型信息中的地理位置"
    url: "https://help.sketchup.com/zh-cn/geolocation-model-info"
---

# 添加位置、正北与场地环境

**文件 → 添加位置**打开**模型地理定位**。搜索地址或地名，再拖动图钉使模型与地图对齐。在侧栏读取经纬度。

- 调整正北箭头或**正北偏移**，使方向符合实际场地。北向角表示地理北向与模型方向的关系。只移动绘图轴改变的是绘图基准。

- 选**继续 → 跳过导入**可只保存位置，不载入场地几何。通过**窗口 → 模型信息 → 地理位置**查看已保存坐标。

![绿轴与正北方向 · 平面底图与高程网格](./assets/controls.svg)

- 在**添加现场环境**调整导入边界。平面场地适合平面底图，**高程场地**提供地形。两者都导入时，通过地理位置内容标记切换。

- 地图分辨率控制影像细节，**地形网格**密度控制三角面数量。仅在坡度变化需要时增加密度。提高影像清晰度不会增加高程采样。
