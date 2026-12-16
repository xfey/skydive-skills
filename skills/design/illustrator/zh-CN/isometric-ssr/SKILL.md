---
name: illustrator-isometric-ssr
title: "用 SSR 缩放、倾斜和旋转制作等距三视面"
description: "用精确的纵向比例和三组正负角度，把平面图稿投到 30° 等距网格上。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [等距网格, 等轴测, SSR, 缩放, 倾斜, 旋转]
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

# 用 SSR 缩放、倾斜和旋转制作等距三视面

用三个独立的 100 px 正方形起步，各自和面内细节编组。三个面都从平面原稿开始变换。

1. 每个面分别选 `对象 > 变换 > 缩放`，用**不等比**，设**水平 100%、垂直 86.6025%**。纵向系数为 **cos 30° = √3/2**。
2. 顶面选 `对象 > 变换 > 倾斜`，轴选**水平**，角度 **+30°**。双击**旋转工具（R）**输入 **−30°**。外接框约为 **173.205 × 100 px**。

![三步投影顶面，纵向缩放到 100 × cos 30°，倾斜 +30°，再旋转 −30°](./assets/setup.svg)

3. 左面水平倾斜 **−30°**，再旋转 **−30°**。右面水平倾斜 **+30°**，再旋转 **+30°**。两边外沿都应竖直。
4. 按 **Cmd+U**（Windows **Ctrl+U**）开启 `视图 > 智能参考线`。拽住锚点，把侧面的对应角点吸附到菱形下方两边。
5. 按住 **Option**（Windows **Alt**）沿一条斜边拖动菱形复制，距离为一个边长。按 **Cmd+D**（Windows **Ctrl+D**）重复成行，再沿另一条斜边复制整行。选格线执行 `视图 > 参考线 > 建立参考线`。

![各面按倾斜、旋转的顺序变换，左面 −30° / −30°，右面 +30° / +30°，对齐三个相接的顶点](./assets/result.svg)
