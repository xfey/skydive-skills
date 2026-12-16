---
name: sketchup-cad-export
title: "二维图形与三维模型导出"
description: "按图纸比例导出视图，按实体类型输出网格，或生成透明位图。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["二维图形", "三维模型", "DWG", "DXF", "PNG"]
sources:
  - title: "SketchUp · 导入和导出 CAD 文件"
    url: "https://help.sketchup.com/zh-cn/sketchup/importing-and-exporting-cad-files"
  - title: "SketchUp · Importing and Exporting Image Files"
    url: "https://help.sketchup.com/zh-cn/sketchup/importing-and-exporting-image-files"
  - title: "SketchUp · 查看模型"
    url: "https://help.sketchup.com/zh-cn/sketchup/viewing-model"
---

# 二维图形与三维模型导出

输出平面或立面时，设**相机 → 平行投影**并选对应**标准视图**。**文件 → 导出 → 二维图形 → DWG/DXF**将当前投影转换为线条。

- 在**选项 → 绘图比例和大小**选**全比例**输出 1:1 CAD 几何体。1:50 表示输出 1 单位对应模型同单位 50。另选接收端 AutoCAD 版本。

- **轮廓线**选**无**使用标准线宽。**带宽度的多段线**保留粗轮廓。将轮廓独立成层，便于后续制图控制。

![二维图形  ·  立面 · 三维模型  ·  空间网格](./assets/controls.svg)

- **文件 → 导出 → 三维模型 → DWG/DXF → 选项**保留空间几何。按接收软件需要选择面、边线、辅助几何、尺寸、文字或材质。

- 若提供网格类型，**平面分面**（Polyface）保留多边形面片便于编辑。**平滑**（SubD）用于细分流程，需兼容的新版 CAD。

- 位图输出用**二维图形 → PNG → 选项**，取消**使用视图大小**并设置像素尺寸。**透明背景**去掉底色，**线条比例乘数**调整显示线宽。
