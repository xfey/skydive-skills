---
name: sketchup-layout-rendering
title: "LayOut 光栅、矢量与混合渲染"
description: "选择视口线条质量与贴图显示方式，区分屏幕和输出分辨率。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["LayOut", "光栅", "矢量", "混合", "输出替代"]
sources:
  - title: "LayOut · Rendering Models"
    url: "https://help.sketchup.com/zh-cn/layout/rendering-models"
  - title: "LayOut · Document Setup"
    url: "https://help.sketchup.com/zh-cn/layout/document-setup"
  - title: "LayOut · Working with Dashes in SketchUp Files"
    url: "https://help.sketchup.com/zh-cn/layout/styling-sketchup-linework"
---

# LayOut 光栅、矢量与混合渲染

选模型视口 → **SketchUp 模型 → 视口**选择渲染模式。**自动**随修改渲染，关闭后可批量编辑再单击**渲染**。

- **光栅**将面、文字和边线渲染成像素。适合手绘线、雾效和后边线。放大超过位图分辨率后可见像素。

- **矢量**生成可放大且清晰的模型线条与纯色填充。图像纹理及部分屏幕效果会消失。密集模型可能产生大量路径。

![光栅  ·  像素阶梯 · 混合  ·  矢量轮廓](./assets/controls.svg)

- **混合**把矢量边线和光栅面、贴图、阴影合成。两部分都要完成，重新生成通常耗时更长。

- **窗口 → 文档设置 → 渲染**分别设置编辑用的**显示分辨率**与打印导出用的**输出分辨率**。复杂图纸可降低前者改善操作响应。

- **输出替代**可在导出时把光栅视口转为矢量或混合。成品必须保留光栅专有效果时取消勾选。画布与 PDF 不一致时可检查此处。
