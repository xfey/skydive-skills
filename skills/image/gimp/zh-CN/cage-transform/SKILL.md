---
name: gimp-cage-transform
title: "框架变换的边界与形变"
description: "移动封闭多边形的控制点，重新分配内部像素。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["框架变换", "框架轮廓", "顶点", "变形框架", "几何变换"]
sources:
  - title: "GIMP 3.0 — Cage Transform"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-cage.html"
  - title: "GIMP 3.0 — Transform Tools"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tools-transform.html"
---

# 框架变换的边界与形变

编辑框架定义作用范围，变形阶段才重新分布框内像素。

`工具 > 变换工具 > 框架变换`，快捷键 **Shift+G**

1. 在要改变的区域稍外侧放点。轮廓需要急转处加密。
2. 点起点闭合。GIMP 计算映射后切到变形模式。
3. 拖动顶点使区域变形，框选相邻点可一起移动一段边界。

![框架轮廓 · 顶点 · 变形框架](./assets/diagram.svg)

4. 切回框架编辑可修订初始轮廓。调整形状时避免线段交叉。
5. 检查框架移开后腾出的区域，比较用颜色填充原位置的选项。按 **Enter** 提交。
