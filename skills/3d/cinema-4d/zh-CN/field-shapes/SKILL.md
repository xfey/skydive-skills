---
name: cinema-4d-field-shapes
title: "线性域与形状域的衰减范围"
description: "按采样强度所依赖的空间距离选择域的形状。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["域", "线性域", "球体域", "圆环域"]
sources:
  - title: "Cinema 4D 2026 · Linear Field · Field"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FLINEAR-ID_FIELDPROPERTIES.html"
  - title: "Cinema 4D 2026 · Spherical Field · Field"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FSPHERE-ID_FIELDPROPERTIES.html"
  - title: "Cinema 4D 2026 · Field"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/58091.html"
  - title: "Cinema 4D 2026 · Cone Field"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FCONE.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 线性域与形状域的衰减范围

按采样强度所依赖的空间距离选择域的形状。

- 打开**简易 → 域**创建线性域，方向设为运动轴。在线性重映射下，长度加倍会使过渡段内单位距离的变化率减半。

- 在对象管理器移动域对象，即可扫过静止克隆。**修剪到外形**影响范围外的采样如何与下层混合。

![线性域 (长度与方向) · 球体域 (中心 → 半径) · 圆环域 (环与管径)](./assets/controls.svg)

- **球体域**按中心距离衰减，**立方体域**可独立调三轴尺寸。**圆柱体域**两端平直，**胶囊体域**两端圆滑，**圆锥体域**半径沿轴变化。

- **圆环域**可保留空心区域。分开调整环半径和管径。用重映射曲线收紧过渡，无需缩小整个体积。
