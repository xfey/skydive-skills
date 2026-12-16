---
name: fusion-mesh-print
title: "另存为网格、网格精度与切片软件传递"
description: "选择 STL 或 3MF，细化曲面网格并将几何图元发送给本地打印实用程序。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["另存为网格", "STL", "3MF", "3D 打印"]
sources:
  - title: "Autodesk Fusion · 将零部件中的实体另存为 3MF、OBJ 或 STL 文件"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Mesh/files/MESH-SAVE-AS-MESH.htm"
  - title: "Autodesk Fusion · 对设计进行 3D 打印"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-3D-PRINT.htm"
---

# 另存为网格、网格精度与切片软件传递

在**设计**浏览器右键单击实体或零部件，选**另存为网格**。**结构**可选**一个文件**合并输出，或**每个文件一个实体**。

- **3MF** 携带单位，**STL** 存储无单位三角面。将**单位类型**与切片软件的导入约定统一。面数相同时二进制 STL 比 ASCII 小。

- 在**实用程序 → 生成 → 3D 打印**中选**导出**并打开**预览**。展开**优化设置**。减小**曲面偏差**可减小网格与原表面的最大间隙。

![用分面逼近圆弧](./assets/controls.svg)

- **法向偏差**限制角度变化，**最大边长度**也会细分较平坦的区域。设置越严格，三角面数量和文件体积越大。

- 直接发送时将**准备类型**设为**打印实用程序**。在**应用程序**中选择已安装的切片软件，或用**自定义**定位程序，选格式后确认。
