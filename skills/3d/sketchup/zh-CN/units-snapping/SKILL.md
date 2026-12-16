---
name: sketchup-units-snapping
title: "模型单位、显示精度与捕捉步长"
description: "控制显示数值与光标步长，区分单位切换和几何缩放。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["模型信息", "单位", "长度捕捉", "角度捕捉"]
sources:
  - title: "SketchUp · Managing Units of Measurement"
    url: "https://help.sketchup.com/zh-cn/managing-units-measurement"
  - title: "SketchUp · Using the Measurements Box"
    url: "https://help.sketchup.com/zh-cn/using-measurements-box"
  - title: "SketchUp · 缩放模型或模型部分"
    url: "https://help.sketchup.com/zh-cn/sketchup/scaling-your-model-or-parts-your-model"
---

# 模型单位、显示精度与捕捉步长

**窗口 → 模型信息 → 单位**设置当前模型的测量方式。**格式**提供建筑、十进制、工程与分数。

- **十进制**可分别选择长度、面积和体积单位。例如用毫米输入长度，用平方米读取面面积，用立方米查看实体体积。

- **显示精度**控制读数舍入。提高精度可分辨接近的数值或查明近似标记的原因。既有顶点坐标保持不变。

![长度不变  ·  单位切换 · 捕捉  ·  步长 10 mm](./assets/controls.svg)

- **启用长度捕捉**会让光标趋向指定步长的倍数。做微小偏移或捕捉相近端点时可关闭。**角度捕捉**独立设置角度步长。

- 用**显示单位格式**控制是否显示单位后缀。单次输入 ~1.25m~ 仍可覆盖默认单位。

- 切换单位可把 1 m 的边显示为 1000 mm。若要让模型整体按比例改变，按 ~T~ 量取该边，再输入目标长度。
