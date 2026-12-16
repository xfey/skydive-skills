---
name: fusion-drawing-dimensions
title: "工程图中心标记、尺寸标注与公差"
description: "定位圆形特征，放置关联标注并表示允许的尺寸变化。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["中心标记", "中心线", "尺寸标注", "公差"]
sources:
  - title: "Autodesk Fusion · 创建中心线"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Drawing/files/DWG-ADD-CENTERLINE.htm"
  - title: "Autodesk Fusion · 创建中心标记"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Drawing/files/GUID-1A67B648-E351-4E59-B587-CA8C5C541BC5.htm"
  - title: "Autodesk Fusion · 在图纸上创建尺寸标注"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Drawing/files/DWG-CREATE-DIMENSION.htm"
  - title: "Autodesk Fusion · “标注”参考（“工程图”工作空间）"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Drawing/files/DWG-REF-DIMENSION-DLG.htm"
  - title: "Autodesk Fusion · Fusion 键盘快捷键参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# 工程图中心标记、尺寸标注与公差

在**工程图**中，尺寸用于标注投影模型。零件形状应在设计中通过驱动几何图元修改。

- **几何图元 → 中心标记**（**C**）选圆边。**中心线**选两条边。双击视图可按特征类型自动添加中心标记和中心线。

- 按 **D** 启动**尺寸标注 → 尺寸标注**。选参照后移动指针，放置线性、角度、半径或直径标注。用**对齐标注**标出视图中斜线的实际线长。

![等效的公差表示](./assets/controls.svg)

- 双击标注并启用**公差**。**对称**输入单个 ± 值，20 ±0.10 表示 19.90 至 20.10。**偏差**显示上下偏差，**极限**显示两个允许的极限尺寸。

- **配合**指定孔或轴的基准系统与等级。若模型编辑导致参照失效，可从**注释监视器**警告中选**重新关联**并拾取替代几何图元。
