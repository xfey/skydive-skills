---
name: illustrator-isometric-ssr
title: "等距投影：各平面的缩放、倾斜与旋转参数"
description: "缩放、倾斜和旋转（SSR）通过统一的垂直比例和三组有符号角度，将路径投影到三个等距平面。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [等距投影, SSR, 缩放, 倾斜, 旋转]
sources:
  - title: "缩放对象"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/reshape-transform-objects/scale-objects.html"
  - title: "倾斜对象"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/reshape-transform-objects/shear-objects.html"
  - title: "使用参考线对齐图形对象"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/measure-and-align/grids-and-guides/align-graphic-objects-with-guides.html"
  - title: "How to Create Advanced Isometric Illustrations Using the SSR Method | Envato Tuts+"
    url: "https://design.tutsplus.com/tutorials/how-to-create-advanced-isometric-illustrations-using-the-ssr-method--vector-1058"
---

# 等距投影：各平面的缩放、倾斜与旋转参数

用独立副本依次执行三项变换。命令会改写路径坐标，需要后续修改时保留平面原稿。

1. **统一缩放**　执行 `对象 > 变换 > 缩放`，选**不等比**，水平 **100%**，垂直 **86.6025%**（cos 30° = √3/2）。
2. **顶面**　在 `对象 > 变换 > 倾斜` 中选**水平**轴，输入 **+30°**。双击**旋转工具**（**R**）输入 **−30°**。100 px 正方形变为外接框约 173.205 × 100 px 的菱形。

![三步投影顶面 · 纵向缩放到 100 × cos 30° · 倾斜 +30°，再旋转 −30°](./assets/setup.svg)

3. **侧面**　从已缩放的副本开始，先水平倾斜再旋转。左面用 **−30° / −30°**，右面用 **+30° / +30°**。两侧外缘均为竖直线。
4. **拼接平面**　按 **Cmd+U**（Windows **Ctrl+U**）开启 `视图 > 智能参考线`。从角点拖动，让侧面对应顶点吸附到顶面下方两条边的端点。
5. **重复成网格**　按住 **Option**（Windows **Alt**）沿一条边拖动复制，位移为一个边长。按 **Cmd+D**（Windows **Ctrl+D**）重复成行，再沿另一条边复制整行。选 `视图 > 参考线 > 建立参考线`。

![各面按倾斜、旋转的顺序变换 · 左面 −30° / −30°，右面 +30° / +30° · 对齐三个相接的顶点](./assets/result.svg)
