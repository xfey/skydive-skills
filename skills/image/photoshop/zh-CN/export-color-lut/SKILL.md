---
name: photoshop-export-color-lut
title: "颜色查找表与 CUBE LUT 导出"
description: "将全局调色导出为 3D LUT，用差值模式比较查找表与原调整层的效果。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [颜色查找, LUT, CUBE, 调色, 差值]
sources:
  - title: "在桌面版 Photoshop 中导出颜色查找表 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/save-and-export/export-files-to-different-formats/export-color-lookup-tables.html"
  - title: "使用曲线调整来调整颜色和色调 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/adjust-color/color-corrections/adjust-color-and-tone-with-curves.html"
  - title: "How to Make a LUT In Photoshop - PhotoshopCAFE"
    url: "https://photoshopcafe.com/make-lut-photoshop/"
---

# 颜色查找表与 CUBE LUT 导出

LUT 把每个输入颜色映射到一个输出颜色。导出文档里只保留全局调色，移除暗角、颗粒、局部蒙版和锐化。

1. 用拼合后带 **背景** 图层的 RGB 副本。在上方加 **曲线** 和 **可选颜色**，调整蒙版保持全白。
2. 选 `文件 > 导出 > 颜色查找表`，输入说明，设 **网格点 32**，勾选 **CUBE**。曲线很陡时可改 **64**，文件会增大。
3. 按 **Shift+Option+Cmd+E**（Windows **Shift+Alt+Ctrl+E**）盖印并隐藏盖印层。隐藏原调整层。紧贴背景上方选 `图层 > 新建调整图层 > 颜色查找`。

![颜色查找表，输入颜色，三维网格，输出颜色](./assets/diagram.svg)

4. 选 **载入 3D LUT**，加载文件。显示顶层盖印，设 **差值**。接近黑色说明吻合，明显亮块常来自局部效果或重复调色。
5. 隐藏盖印层。其他照片用相同 RGB 配置文件，通过 **颜色查找** 图层不透明度调强度。

![对照图层，盖印，原调整层，颜色查找](./assets/settings.svg)
