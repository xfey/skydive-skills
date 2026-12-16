---
name: sketchup-ifc-exchange
title: "IFC 分类与空间层次"
description: "分配 IFC 类型，选择标记映射，并控制导出时的空间结构。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["IFC", "分类器", "空间层次", "IFC4"]
sources:
  - title: "SketchUp · 导入和导出 IFC 文件"
    url: "https://help.sketchup.com/zh-cn/importing-and-exporting-ifc-files"
  - title: "SketchUp · Classifying Objects in SketchUp"
    url: "https://help.sketchup.com/zh-cn/sketchup/classifying-objects-sketchup"
  - title: "SketchUp · Importing, Exporting, and Deleting Classifications"
    url: "https://help.sketchup.com/zh-cn/sketchup/importing-exporting-and-deleting-classifications"
---

# IFC 分类与空间层次

选组件 → **实体信息 → 高级属性 → 类型**，或在**分类器**工具栏选分类系统及类别。缺少的系统可在**窗口 → 模型信息 → 分类**中载入。

- 分类器单击通常修改该定义的所有实例。应用时按住 **Shift** 可仅作用于单击的对象。选**类型 → 未定义**可移除分类。

- **文件 → 导入 → IFC → 选项**可设**保留绘图原点**。选择**使用 IFC 类、使用 IFC 图层**或**不创建标记**控制导入对象的组织方式。

![组件 → IFC 类别 · 标准空间层次](./assets/controls.svg)

- 打开**文件 → 导出 → 三维模型 → IFC 文件 → 选项**。SketchUp 2026 双平台均支持 IFC2x3 和 IFC4。2025 版 Mac 导出使用 IFC4。

- **标准 IFC 层次结构**可补充缺失的 IfcProject、IfcSite 和 IfcBuilding 容器。接收端已有层级要求时，先核对大纲结构。

- 按兼容性选择**几何图形细分**输出面片，或选**实体**（Body）表达几何。分别设置仅选中项与隐藏几何选项来控制交付范围。
