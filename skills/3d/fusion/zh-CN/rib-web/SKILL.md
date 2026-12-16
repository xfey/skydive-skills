---
name: fusion-rib-web
title: "加强筋与网状加强筋的延伸方向"
description: "让开放轮廓沿平行或垂直于草图平面的方向生成薄壁支撑。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["加强筋", "网状加强筋", "到下一个"]
sources:
  - title: "Autodesk Fusion · 创建加强筋"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-RIB.htm"
  - title: "Autodesk Fusion · 创建网状加强筋"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-WEB.htm"
  - title: "Autodesk Fusion · 加强筋参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-REF-RIB.htm"
  - title: "Autodesk Fusion · 网站加强筋参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-REF-WEB.htm"
---

# 加强筋与网状加强筋的延伸方向

根据草图到支承实体的方向，在**实体 → 创建**中选择**加强筋**或**网状加强筋**。

- **加强筋**从开放轮廓出发，沿平行于草图平面的方向延伸。在侧视图绘制外露边，厚度跨越该平面。

- **网状加强筋**使线网沿垂直于草图平面的方向延伸。在俯视图绘制布局，深度朝向承接面。

![深度与草图平面的关系](./assets/controls.svg)

- **对称**在轮廓两侧各分配总厚度的一半。使用单侧厚度时可翻转方向，让指定一侧保持在参照边界上。

- **到下一个**延伸至最近的面，**距离**直接指定深度。若预览朝实体外延伸，反转延伸方向。
