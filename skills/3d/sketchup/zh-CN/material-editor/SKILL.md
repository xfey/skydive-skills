---
name: sketchup-material-editor
title: "纹理尺寸、着色与不透明度"
description: "统一编辑材质，或先复制再修改图像与平铺尺寸。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["材质", "着色", "不透明度", "纹理尺寸"]
sources:
  - title: "SketchUp · Editing Materials"
    url: "https://help.sketchup.com/zh-cn/sketchup/editing-materials"
  - title: "SketchUp · Create Your Own Materials"
    url: "https://help.sketchup.com/zh-cn/creating-materials"
  - title: "SketchUp · Navigating the Materials Panel"
    url: "https://help.sketchup.com/zh-cn/navigating-materials-panel"
---

# 纹理尺寸、着色与不透明度

按 `B` 进入**材质 → 模型中**。取样已用材质后打开**编辑**。使用颜色面板的 macOS 版本可双击模型内色块进入编辑器。

- 修改材质会更新所有使用位置。若只调整部分面，用**复制**或由原图另建材质，再把新材质赋给这些面。

- 启用**使用纹理图像**，指定一个平铺单元的实际宽度，如 `600mm`。链条图标联动宽高，解除链接可沿单轴拉伸。

![300 mm  ·  四个单元 · 600 mm  ·  两个单元](./assets/controls.svg)

- 有**着色**选项时可改变纹理色调并保留明暗层次。**重置颜色**恢复图像本色。**不透明度**从 0 完全透明到 100 完全不透明。

- 在 **SketchUp → 设置 → 应用程序**（Windows **窗口 → 首选项 → 应用程序**）中指定图像编辑器。从纹理控件启动外部编辑器，修改后保存到打开的图像。

- 只改一个面的起点或角度时，右键用**纹理 → 位置**。平铺尺寸是材质属性，贴图定位则属于具体的面。
