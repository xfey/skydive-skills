---
name: fusion-cam-2d-milling
title: "2D 自适应粗加工与 2D 轮廓"
description: "控制径向切入量、分层深度、加工余量和轮廓精加工侧。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["2D 自适应清除", "2D 自适应粗加工", "2D 轮廓"]
sources:
  - title: "Autodesk Fusion · 生成 2D 自适应粗加工刀具路径"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-CAM/files/2D-ADAPTIVE-STEPS.htm"
  - title: "Autodesk Fusion · 2D 自适应粗加工参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-CAM/files/GUIDA73542E9-ED9C-4BD9-A87D-3A0ECA8BEB41.htm"
  - title: "Autodesk Fusion · 生成 2D 轮廓刀具路径"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-CAM/files/2D-CONTOUR-STEPS.htm"
  - title: "Autodesk Fusion · 2D 轮廓参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-CAM/files/GUID75B6821B-DE26-4E3B-AF10-4A54131CD9E4.htm"
---

# 2D 自适应粗加工与 2D 轮廓

用**制造 → 铣削 → 2D → 2D 自适应粗加工**清除平底区域。**2D 轮廓**沿选定链在指定深度加工。

- 选刀后在**几何图元 → 加工区域选择**中拾取面、边或草图。单击红箭头反向。逆时针表示内部区域，顺时针表示凸台。

- **加工路径 → 最优负载**控制径向切入量。**分层铣深 → 最大粗加工下刀步距**限制每层轴向深度。**高度**指定 Z 向边界。

![区域清除与侧壁精加工](./assets/controls.svg)

- **加工余量**保留材料。径向余量控制侧壁，轴向余量控制底面。只需精修侧壁时分别指定两值。

- **2D 轮廓**在**轮廓选择**中拾取精加工边。用所选轮廓作为**底部高度**基准。根据刀具半径补偿的执行位置选择**补偿类型**。
