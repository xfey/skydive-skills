---
name: gimp-handle-transform
title: "控制柄变换与固定定位点"
description: "用一至四个控制柄把图层配准到固定点。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["控制柄变换", "单点平移", "两点旋转", "四点透视", "几何变换"]
sources:
  - title: "GIMP 3.0 — Handle Transform"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-handle-transform.html"
  - title: "GIMP 3.0 — Transform Tools"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tools-transform.html"
---

# 控制柄变换与固定定位点

拖动一个控制柄时其他点保持不动。控制柄数量决定变形方式。

`工具 > 变换工具 > 控制柄变换`，快捷键 **Shift+L**

1. 在添加/变换模式单击放首个控制柄。仅有一个时拖动会平移目标。
2. 加入第二点。围绕固定点拖动可旋转并等比缩放。
3. 三个不共线的点允许切变和非等比缩放。沿需固定的边放两点。

![单点平移 · 两点旋转 · 四点透视](./assets/diagram.svg)

4. 第四点启用透视调整。各点留出足够距离以免变动过于敏感。
5. 用移动模式只移动控制柄，或用移除模式减少点数。按 **Enter** 应用。
