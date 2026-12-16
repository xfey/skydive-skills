---
name: gimp-perspective-correction
title: "正向透视与反向校正网格"
description: "把矩形投到四边形，或校直汇聚的线条。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["透视", "原始平面", "网格", "校正结果", "几何变换"]
sources:
  - title: "GIMP 3.0 — 透视"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-perspective.html"
  - title: "GIMP 3.0 — Transform Tools"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tools-transform.html"
---

# 正向透视与反向校正网格

方向决定网格表示目标结果还是变形的输入。

`工具 > 变换工具 > 透视`，快捷键 **Shift+P**

1. 选图层目标，启用足够多的网格线以对照两组边缘。
2. 正常正向模式下将各角拖到预定位置。在内部拖动可移动整个网格。
3. 校正时选择反向。让网格贴合原图中的变形四边形，逆变换会把它拉直。

![原始平面 · 网格 · 校正结果](./assets/diagram.svg)

4. 保持各角顺序，对边相交会使映射退化或折叠。
5. 允许扩展以保留外围像素，确认后再裁空角，或另行调整最终宽高比。
