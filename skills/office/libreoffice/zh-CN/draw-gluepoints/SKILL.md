---
name: libreoffice-draw-gluepoints
title: "自定义粘结点与引出方向"
description: "指定连接符的粘合点及其随形状缩放的方式。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "粘结点", "粘合点", "引出方向"]
sources:
  - title: "使用粘结点"
    url: "https://help.libreoffice.org/latest/zh-CN/text/simpress/guide/gluepoints.html"
  - title: "粘结点栏"
    url: "https://help.libreoffice.org/latest/zh-CN/text/simpress/02/10030200.html"
---

# 自定义粘结点与引出方向

在 Draw 或 Impress 中选择`编辑 > 粘结点`调出粘结点工具。

1. 启用**插入粘结点**，选中形状后点击要连接的位置。有填充的形状可在内部布点。

2. 选中粘结点并允许一个或多个引出方向。只允许一侧可让连接符从指定边引出。

![粘结点 · 引出 · 缩放](./assets/draw-gluepoints.svg)

3. **相对的粘结点位置**会在缩放时保持比例位置。关闭后可改用边缘或中心对齐。

4. 退出点编辑，把连接符端点拖至自定义粘结点。引出设置会影响相连的线路。
