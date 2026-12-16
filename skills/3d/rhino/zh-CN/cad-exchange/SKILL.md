---
name: rhino-cad-exchange
title: "3DM 副本与 STEP、IGES 交换"
description: "保留原生文件数据，或为 CAD 交换设置单位、修剪信息和配置。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["SaveAs", "SaveACopy", "Export", "StepUnitsAndTolerance", "3DM", "STEP", "IGES"]
sources:
  - title: "McNeel · Rhino 8 · Save"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/save.htm"
  - title: "McNeel · Rhino 8 · Export"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/export.htm"
  - title: "McNeel · Rhino 8 · STEP (.stp; .step) 导入/导出"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/fileio/step_stp_import_export.htm"
  - title: "McNeel · Rhino 8 · Initial Graphics Exchange Specifications (.iges) 导入/导出"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/fileio/iges_iges_import_export.htm"
---

# 3DM 副本与 STEP、IGES 交换

**文件 → 另存为** `_SaveAs` 会切换当前文件。Rhino 8 **保存一个副本** `_SaveACopy` 继续编辑原文件。**导出选取的物件** `_Export` 只写选集。

- 用 **3DM** 保留图层、定义和视图。**最小化保存**省去可再生成的渲染与分析网格。外部位图可勾选**保存贴图**。

- **STEP** 按接收系统选择 AP214 或 AP242 等配置。**导出参数空间曲线**为支持它的读取器保留二维修剪线。接缝读取有问题时可用**分割封闭曲面**。

![3DM 副本与 STEP、IGES 交换 · 3DM / STEP / IGES](./assets/controls.svg)

- 导入前用**读取 STEP 单位与公差** `_StepUnitsAndTolerance`。STP 导入选项中的**组合曲面**可按面数设上限。

- **IGES** 按目标软件选 **IGES 类型**，核对 **IGES 单位**，在高级选项设公差及曲线最高阶数。以曲面传递后可能需要重新组合。
