---
name: fusion-user-parameters
title: "用户参数、单位表达式与收藏夹"
description: "用同一组带单位的表达式联动草图尺寸与特征距离。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["更改参数", "用户参数", "表达式", "收藏夹"]
sources:
  - title: "Autodesk Fusion · 创建或编辑参数"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-MODIFY-CHANGE-PARAMETERS.htm"
  - title: "Autodesk Fusion · 参数参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/GUID-76272551-3275-46C4-AE4D-10D58B408C20.htm"
  - title: "Autodesk Fusion · 尺寸标注中的表达式和参数"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sketch/files/GUID-715E7B9F-453B-4660-BC8B-E0C7B0E2ED80.htm"
---

# 用户参数、单位表达式与收藏夹

在**设计 → 实体 → 修改 → 更改参数**中，**用户参数**存放命名输入，模型参数则归属于各个操作。

- 点**添加用户参数**，**名称**填 `wall`，**单位**选 mm，**表达式**填 `2 mm`。**值**显示计算结果。

- 在草图尺寸中输入 `wall * 3`，拉伸距离中输入 `wall + 1 mm`。将 `wall` 改为 3 mm 后，两者分别变为 9 和 4 mm。

![一个输入驱动两个距离](./assets/controls.svg)

- 加法两端量纲须相容。长度除以长度得到无单位比值，阵列数量应为无单位整数。用星标把常改的输入加入**收藏夹**。

- 取消**自动计算**可集中修改相关参数，再点**确定**。保持依赖关系单向，避免表达式间接引用自身。
