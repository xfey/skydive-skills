---
name: fusion-cam-setup-wcs
title: "铣削设置、毛坯与 WCS 原点"
description: "定义工件坐标系，区分模型与毛坯基准，指定夹具。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["设置", "毛坯", "工件坐标系", "夹具"]
sources:
  - title: "Autodesk Fusion · 创建设置"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-CAM/files/MFG-CREATE-SETUP.htm"
  - title: "Autodesk Fusion · “设置”选项卡（铣削和切削）参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-CAM/files/MFG-REF-SETUP-MILL.htm"
  - title: "Autodesk Fusion · “毛坯”选项卡参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-CAM/files/MFG-REF-SETUP-STOCK.htm"
  - title: "Autodesk Fusion · “后处理”选项卡参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-CAM/files/MFG-REF-SETUP-POSTPROCESS.htm"
---

# 铣削设置、毛坯与 WCS 原点

在**制造 → 设置 → 新建设置**中选**铣削**。在**模型**中选目标实体，在**夹具**中单独指定装夹几何图元。

- **毛坯 → 模式**可选固定尺寸或相对尺寸的方体、圆柱体。固定尺寸描述已知毛坯，相对尺寸随模型变化并在侧面、顶部和底部留料。

- **工件坐标系 (WCS) → 方向**选**选择 Z 轴/平面和 X 轴**。平面法线确定 Z，直边确定 X。翻转 Z 使其从加工面向外。

![毛坯与工件坐标](./assets/controls.svg)

- **原点 → 毛坯边界盒点**跟随毛坯，**模型盒点**跟随零件。顶部留料 2 mm 时，两者顶面原点的 Z 坐标相差 2 mm。

- **选择的点**使用明确的定位基准。**后处理 → WCS 偏移**为后处理器指定工件偏移编号，模型内的原点位置保持不变。
