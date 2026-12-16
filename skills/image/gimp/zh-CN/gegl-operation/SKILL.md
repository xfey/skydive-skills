---
name: gimp-gegl-operation
title: "GEGL 操作浏览与滤镜预设"
description: "访问滤镜菜单以外的已安装操作，保存并复用参数。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["GEGL 操作", "查找操作", "参数", "图层效果", "滤镜"]
sources:
  - title: "GIMP 3.0 — GEGL Operation"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-gegl.html"
  - title: "GIMP 3.0 — Common Features"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filters-common.html"
  - title: "GIMP 3.0 — Layer Effects"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-using-layer-effects.html"
---

# GEGL 操作浏览与滤镜预设

可选列表取决于已安装的 GEGL 操作。不同操作会显示不同控件。

`工具 > GEGL 操作`

1. 选择绘制目标，在选择器中指定操作。3.0 也能按 **/** 直接搜索 GEGL 操作。
2. 按需用选区限定输入。邻域滤镜可能取到附近像素，需观察边界预览。
3. 提供分割预览时把分隔线移到重要过渡处。先调整操作本身，再改变混合不透明度。

![查找操作 · 参数 · 图层效果](./assets/diagram.svg)

4. 支持预设时用选择器旁的加号保存命名设置。用于另一层时按尺寸修改以像素计的半径。
5. 支持时取消合并滤镜以保留可编辑的 fx 条目。需要额外输入图像的操作可能要求合并。
