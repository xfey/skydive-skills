---
name: cinema-4d-hole-grid-circle
title: "网格补洞与适合圆"
description: "可按周围布线补洞，也可先把边界整圆再填充。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["封闭多边形孔洞", "边界", "网格", "适合圆"]
sources:
  - title: "Cinema 4D 2026 · Close Polygon Hole · Options"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLCLOSEHOLE-MDATA_MAINGROUP.html"
  - title: "Cinema 4D 2026 · Fit Circle · Options"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLFITCIRCLE-MDATA_MAINGROUP.html"
  - title: "Cinema 4D 2026 · Keyboard Shortcuts"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/Shortcuts.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 网格补洞与适合圆

可按周围布线补洞，也可先把边界整圆再填充。

- 按 **M~D** 封闭多边形孔洞。悬停在开放边上预览范围。外轮廓也可能被识别为孔洞，应单击实际要补的边界。

- **基本**可填三角面、四边面或 N 边形。**网格**参考邻面曲率，尽量铺四边面。均匀布线和近似直角的转角有助于确定方向。

![边界 (M~D) · 网格 (四边面补片) · 适合圆 (等间距)](./assets/controls.svg)

- 圆形开口可先选边界，用 **⇧C → 适合圆**，开启**等间距**重新分布圆周顶点，再决定是否补面。

- 开启投射到曲面可贴合原网格曲率，关闭则得到共面圆环。拟合整片面时用调整内点重新分布内部顶点。
