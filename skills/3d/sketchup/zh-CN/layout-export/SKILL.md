---
name: sketchup-layout-export
title: "LayOut 导出 PDF 与 DWG 图纸"
description: "控制页码范围、图像质量、CAD 图层映射与模型空间输出。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["LayOut", "PDF", "DWG", "DXF", "模型空间"]
sources:
  - title: "SketchUp · 创建 PDF"
    url: "https://help.sketchup.com/zh-cn/create-pdf"
  - title: "LayOut · Exporting CAD Data from LayOut"
    url: "https://help.sketchup.com/zh-cn/layout/exporting-cad-data-layout"
  - title: "LayOut · Document Setup"
    url: "https://help.sketchup.com/zh-cn/layout/document-setup"
---

# LayOut 导出 PDF 与 DWG 图纸

在 LayOut 选**窗口 → 文档设置 → 纸张**设定图幅。在**渲染**中指定输出分辨率，并查看**输出替代**是否在导出时转换光栅视口。

- **文件 → 导出 → PDF**生成一个多页文件。macOS 在导出框点**选项**（Windows 先命名并点**保存**），选择全部页面或指定范围。

- **压缩图像**控制文件大小与位图细节。启用**从 LayOut 图层创建 PDF 图层**可在阅读器切换图层。按实际大小打印以保持视口比例。

![PDF  ·  多页合一 · CAD  ·  分页输出](./assets/controls.svg)

- CAD 用**文件 → 导出 → DWG/DXF**。指定页码和 AutoCAD 版本。取消**每页导出为单独文件**可将多张图纸合入同一文件。

- 检查图层范围、**按图层着色**和**忽略填充**。要输出填充须取消忽略填充。叠放的 SketchUp 视口可能在 CAD 中产生重合线条。

- **全部导出至模型空间**按当前纸张尺寸放置实体，1:50 视口仍为图纸尺寸。需要实际大小的三维几何时，在 SketchUp 用**文件 → 导出 → 三维模型**。
