---
name: rhino-mesh-export
title: "STL、3MF 网格精度与 OBJ 属性"
description: "设置网格弦高误差，保留打印或多边形编辑需要的属性。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Export", "Mesh", "STL", "3MF", "OBJ", "网格精度"]
sources:
  - title: "McNeel · Rhino 8 · Mesh"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/mesh.htm"
  - title: "McNeel · Rhino 8 · Stereolithography (.stl) 导入/导出"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/fileio/stereolithography_stl_import_export.htm"
  - title: "McNeel · Rhino 8 · Windows Metafile (.3mf) 导出"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/fileio/3mf.htm"
  - title: "McNeel · Rhino 8 · OBJ (.obj) 导入/导出"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/fileio/wavefront_obj_import_export.htm"
  - title: "McNeel · Rhino 8 · Export"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/export.htm"
---

# STL、3MF 网格精度与 OBJ 属性

用**文件 → 导出选取的物件** `_Export`。反复导出时先用**网格 → 从 NURBS 物件** `_Mesh` 生成可复用的网格。

- 在**详细设置**减小**边缘至曲面的最大距离**以限制边中点偏差。减小**最大角度**可细分法线变化大的区域。限制越小，面数通常越多。

- 用**预览**查看弯曲边缘。组合曲面应关闭**不对齐接缝顶点**以匹配网格边缘。已有网格需编辑或重构才能增加细节。

![STL、3MF 网格精度与 OBJ 属性 · 粗网格 / 细网格 / OBJ](./assets/controls.svg)

- **STL** 输出三角面且没有可靠单位声明。与切片软件统一单位，选**二进制**减小文件。打印前处理开放物件警告。**3MF** 可携带模型单位并封装打印模型。

- **OBJ** 选**网格物件**，导出贴图坐标、顶点法线与材质定义。Y 轴向上的软件用**将 Rhino 的 Z 轴对应为 OBJ 的 Y 轴**。同时交付 MTL 与图像文件。
