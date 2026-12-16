---
name: gimp-brush-dynamics
title: "动态绘画的映射与压感曲线"
description: "把笔压、速度或淡出距离连接到笔刷输出。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["动态绘画", "笔压", "速度", "淡出", "输入设备"]
sources:
  - title: "GIMP 3.0 — Dynamics"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-dynamics.html"
  - title: "GIMP 3.0 — Input Devices"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-prefs-input-devices.html"
  - title: "GIMP - GIMP 3.0 Release Notes"
    url: "https://www.gimp.org/release-notes/gimp-3.0.html"
---

# 动态绘画的映射与压感曲线

动态矩阵连接输入与输出，曲线改变每条连接的响应。

`窗口 > 可停靠对话框 > 动态绘画`

1. 再制内置动态预设并编辑副本。先在矩阵中只勾选笔压控制大小，单独测试。
2. 在编辑器选大小输出。抬高曲线低压段，使起笔更粗。
3. 鼠标可将速度映射到不透明度，或将淡出映射到大小，再在工具选项设淡出长度。

![动态映射 · 响应曲线 · 压感笔触](./assets/diagram.svg)

4. 在画笔选项选此预设。3.0 勾选**启用动态**。2.10 可选关闭动态的预设停用映射。
5. 压感始终不变时到 `GIMP > 输入设备`（Windows/Linux 为`编辑 > 输入设备`）检查笔设备。保持速度一致，比较轻压和重压。
