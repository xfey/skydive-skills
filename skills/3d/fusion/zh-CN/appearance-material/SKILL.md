---
name: fusion-appearance-material
title: "物理材料、外观替代与贴图"
description: "设定物理属性、覆盖指定面的外观，并让图像跨越相切面。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["物理材料", "外观", "贴图"]
sources:
  - title: "Autodesk Fusion · 将物理材料应用于设计中的零部件和实体"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/GUID-4897BAE8-65BB-48FA-B764-D3749B32F6B2.htm"
  - title: "Autodesk Fusion · 将外观应用于设计中的零部件、实体和面"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/GUID-D59206EC-875D-4890-8088-AD23E5364951.htm"
  - title: "Autodesk Fusion · 添加贴图"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Render/files/GUID-390648E9-6F4D-40BF-AB5C-1E623841E9BE.htm"
  - title: "Autodesk Fusion · Fusion 键盘快捷键参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# 物理材料、外观替代与贴图

**设计 → 修改 → 物理材料**控制工程属性。**外观**（**A**）可独立控制着色和表面效果。

- 将库中材料拖到实体或零部件上。体积 V 固定时，密度 ρ 通过 m = ρV 改变质量。单独替代外观不会改变质量。

- 在**渲染 → 设置 → 外观**的**应用到**中选**实体/零部件**或**面**。将色样拖到目标上。面的外观优先于下层外观。

![各项指定的作用范围](./assets/controls.svg)

- 编辑**在此设计中**的色样会更新所有使用该外观的对象。若要单独修改，先复制色样。

- **设置 → 贴图**将图像放在面上。调整不透明度、位置、比例和翻转。启用**链选面**可让图像包覆相连的相切面。
