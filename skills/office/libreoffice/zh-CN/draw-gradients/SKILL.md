---
name: libreoffice-draw-gradients
title: "渐变填充与透明度"
description: "控制渐变几何形态，分别调整颜色与透明度。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "区域", "渐变", "透明度"]
sources:
  - title: "创建渐变填充"
    url: "https://help.libreoffice.org/latest/zh-CN/text/sdraw/guide/gradient.html"
  - title: "「区域」窗口"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/05210000.html"
---

# 渐变填充与透明度

选中闭合对象，打开`格式 > 区域`，选择一种渐变填充作为起点。

1. 线性渐变沿一个方向过渡，轴向渐变呈镜像，径向渐变从中心向外扩展。

2. 方向型渐变设置角度，中心型渐变设置 X、Y 中心偏移。边界参数保留一段起始纯色带。

![线性 · 径向 · 透明度](./assets/draw-gradients.svg)

3. 调整端点颜色与强度。用**添加**保存命名预设以便复用。

4. 在透明度页选均匀透明或渐变透明。0% 为不透明，100% 为完全透明。
