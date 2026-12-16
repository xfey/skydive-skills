---
name: gimp-unified-transform
title: "统一变换的控制柄与轴心"
description: "在一次重采样中组合缩放、旋转、切变和透视。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["统一变换", "轴心", "切变", "透视", "缩放"]
sources:
  - title: "GIMP 3.0 — Unified Transform"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-unified-transform.html"
  - title: "GIMP 3.0 — Transform Tools"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tools-transform.html"
---

# 统一变换的控制柄与轴心

指针位置决定操作，确认一次即可应用组合变换。

`工具 > 变换工具 > 统一变换`，快捷键 **Shift+T**

1. 先指定图层、选区、路径或图像目标。网格内拖动平移，网格外拖动旋转。
2. 拖方形控制柄缩放。约束缩放可保留比例，约束旋转可按 15° 递增。
3. 拖边上的菱形做切变，拖角落方框内的小菱形调透视。

![缩放控制柄 · 切变 · 轴心](./assets/diagram.svg)

4. 移动中心十字定位轴心。开启对应的从轴心变换选项可绕该点扩展。
5. 确认裁切与插值后按 **Enter**。按 **Esc** 取消预览，不会提交部分变换。
