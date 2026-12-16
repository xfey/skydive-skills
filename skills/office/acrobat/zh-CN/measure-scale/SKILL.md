---
name: acrobat-measure-scale
title: "测量比例、距离、周长与面积"
description: "用已知长度校准图纸比例，把测量顶点对齐页面路径。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["测量工具", "缩放比例", "周长", "面积"]
sources:
  - title: "在 PDF 中使用网格、参考线和测量"
    url: "https://helpx.adobe.com/cn/acrobat/using/grids-guides-measurements-pdfs.html"
  - title: "自定义地理空间测量"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/edit-documents/geospatial-pdfs/change-measurements.html"
---

# 测量比例、距离、周长与面积

用已知长度校准图纸比例，把测量顶点对齐页面路径。

1. 选`所有工具 > 测量对象 > 测量工具`，右键页面选**更改缩放比例和精度**。设图纸与实物单位，例如 1 mm 对 100 mm。精度控制显示的小数位数。

2. 用**距离**测有标注的线段。图上 20 mm 代表 2 m 时用 1∶100。检查**首选项 > 测量 (2D)** 中使用文档比例的选项。阅读倍率无法校准图纸。

![图上长度 → 20 mm · 比例 1 ∶ 100 → 2 m · 图上 20 × 30 mm → 6 m²](./assets/measure-scale.svg)

3. 用对齐端点捕捉距离，点两端并放置尺寸线。**周长**依次点顶点并双击末点。**面积**点回起始顶点闭合多边形。

4. 启用**测量标记**将结果保留为注释。比例因子加倍，长度加倍，面积变为四倍。换到不同比例的图纸要重新核对已知尺寸。
