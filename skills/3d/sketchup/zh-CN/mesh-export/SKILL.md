---
name: sketchup-mesh-export
title: "GLB、USDZ、OBJ 与 STL 导出"
description: "按材质支持、打包方式、网格朝向与单位处理选择交付格式。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["glTF", "GLB", "USDZ", "OBJ", "STL"]
sources:
  - title: "SketchUp · Working with GLTF Files"
    url: "https://help.sketchup.com/zh-cn/sketchup/working-gltf-files"
  - title: "SketchUp · Working with USD Files"
    url: "https://help.sketchup.com/zh-cn/sketchup/working-usdz-files"
  - title: "SketchUp · Exporting OBJ Files"
    url: "https://help.sketchup.com/zh-cn/sketchup/exporting-obj-files"
  - title: "SketchUp · Importing and Exporting STL Files for 3D Printing"
    url: "https://help.sketchup.com/zh-cn/sketchup/importing-and-exporting-stl-files-3d-printing"
---

# GLB、USDZ、OBJ 与 STL 导出

**文件 → 导出 → 三维模型**列出可用导出器。先选格式再开**选项**。支持仅导出所选项时，先在模型内选好对象。

- **GLTF 二进制文件**（`.glb`）把 glTF 几何体及支持的材质贴图打包为单一二进制文件。导出前可用写实面样式检查粗糙度与法线贴图。

- **USDZ** 用于打包 USD 场景。提供相关选项时，**功能级别 → 往返**适合重新导入 SketchUp。**纹理级别 → 烘焙**以更大文件换取映射保真度。

![GLB  ·  单文件打包 · OBJ  ·  配套文件](./assets/controls.svg)

- 使用 **OBJ** 时同时交付 `.obj`、配套 `.mtl` 与导出的纹理文件。接收端需要三角面时选**三角化所有面**，Y 轴向上时选**交换 YZ 坐标**。

- **导出双面**会复制多边形以保留两侧外观。闭合网格宜先将法线统一朝外，避免依赖双层面。

- **STL** 传递三角面，不含材质分配和可靠的单位声明。将 **STL 单位**与切片软件统一，用**二进制**减小文件，导出闭合实体。
