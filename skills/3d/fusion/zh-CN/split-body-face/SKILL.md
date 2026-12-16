---
name: fusion-split-body-face
title: "分割实体与分割面的边界"
description: "把实体分成独立实体，或划分面以局部编辑。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["分割实体", "分割面", "分割工具"]
sources:
  - title: "Autodesk Fusion · 将一个面分割为多个面"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/GUID-BA98BF29-74B5-443D-AA06-02EE52CD7ED5.htm"
  - title: "Autodesk Fusion · 分割实体"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-SPLIT-BODY-SOLID.htm"
---

# 分割实体与分割面的边界

两项命令都位于**设计 → 实体 → 修改**。根据下一操作需要选取的对象决定分割类型。

- 在**分割实体**中选**要分割的实体**，再用平面、面或曲面作**分割工具**。工具须贯穿整个截面。

- 有限曲面未完全贯穿时启用**延伸分割工具**。分割后两侧均保留，可独立移动。

![同一工具的两种分割结果](./assets/controls.svg)

- **分割面**先选承接面。可**使用曲面分割**，也可将曲线**沿矢量**投射，或按**最近的点**映射。

- 新面边界可供局部外观或偏移使用。在后续操作改变该区域前，实体数量与体积均保持不变。
