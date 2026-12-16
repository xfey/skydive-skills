---
name: bambu-studio-path-inspection
title: "走线类型、浮空区域与薄壁"
description: "区分空驶和挤出，向下追查一层判断承托是否缺失。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["预览", "颜色方案", "走线类型", "外墙", "内墙", "稀疏填充"]
sources:
  - title: "Bambu Lab Wiki · 查看切片信息"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/view-slicing-information"
  - title: "BambuStudio · PrintConfig.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/libslic3r/PrintConfig.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 走线类型、浮空区域与薄壁

**预览 → 颜色方案 → 走线类型**。切换图例条目，分别查看**外墙**、**内墙**、**稀疏填充**、**桥接**和**支撑面**。

- 开启**空驶**显示不挤出的移动。拖横向滑块，区分跨过开口的空驶与真正挤料的桥接。

- 收到**浮空区域**警告时找到孤岛首次出现的层。下移一层，桥接需要锚点，独立起线需要下层材料或支撑。

![两端有承托 / 浮空孤岛](./assets/controls.svg)

- 把**悬空墙**与下层轮廓对照，显示下方支撑。底面若从空中开始，可换朝向或绘制强制支撑。

- 薄片消失时切到**线宽**。分别用 Arachne 与经典的检查薄壁重新切片比较。没有路径的特征不会打印出来。
