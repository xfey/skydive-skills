---
name: wps-office-pdf-measure
title: "PDF 比例尺、距离与面积测量"
description: "校准图纸单位，将测量点吸附到图形边界。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS PDF", "比例尺", "距离", "面积"]
sources:
  - title: "WPS PDF测量工具功能使用指南"
    url: "https://help.wps.cn/c/pdf-pzybh/2080534330534547457"
  - title: "Guide to Using Measurement Tool Feature in WPS PDF"
    url: "https://help.wps.com/c/wps-pdf-annotation-protection/2080534330534547457-guide-to-using-measurement-tool-feature-in-wps-pdf"
---

# PDF 比例尺、距离与面积测量

Windows PDF 选 `批注 > 测量工具` 进入测量选项卡。Mac 版工具配置有差异，需有该选项卡才可使用。

1. 先设 **比例尺** 和单位。1:100 时纸上 2 厘米代表实际 2 米。屏幕缩放不改变图纸比例尺。

2. 选 **距离**，依次点起点和终点，分别读取距离、角度、ΔX 与 ΔY。

![比例尺 · 距离 · 面积](./assets/pdf-measure.svg)

3. 选 **周长** 或 **面积** 后依次点击顶点，双击或回到起点结束。面积随线性比例的平方变化。

4. 矢量图可开启吸附端点、中点、交点或路径。扫描图要用已知尺寸检验标定结果。
