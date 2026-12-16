---
name: gimp-mypaint-brush
title: "MyPaint 笔刷的半径与颜料响应"
description: "调整 MyPaint 预设，区分它与普通笔刷动态的控制方式。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["MyPaint 笔刷", "覆盖范围", "笔压", "擦除", "绘画文字"]
sources:
  - title: "GIMP 3.0 — MyPaint Brush"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-mypaint-brush.html"
  - title: "GIMP 3.0 — MyPaint Brushes Dialog"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-mypaint-brush-dialog.html"
---

# MyPaint 笔刷的半径与颜料响应

MyPaint 笔刷自带响应设置，普通 GIMP 笔尖使用另一套引擎。

`工具 > 绘画工具 > MyPaint 笔刷`，快捷键 **Y**

1. 在`窗口 > 可停靠对话框 > MyPaint 笔刷`选预设。压力相同，比较快慢笔触。
2. 调半径控制覆盖范围。预设可能随笔压改变线宽，需对照画布。
3. 基础不透明度与预设值相乘。**1.0** 保留原响应，**0.5** 减半。

![覆盖范围 · 笔压 · 擦除](./assets/diagram.svg)

4. 提高硬度使边缘更实。开启擦除后，可在带透明通道的图层上用同样的笔触减去颜料。
5. 按 **P** 回到普通 GIMP 动态。用独立图层观察多笔叠加的不透明度。
