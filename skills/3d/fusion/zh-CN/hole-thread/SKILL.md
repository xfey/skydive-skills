---
name: fusion-hole-thread
title: "孔口形式、间隙孔与实体化螺纹"
description: "分别设置孔位、孔口几何形状、攻螺纹类型、螺纹长度与显示方式。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["孔", "螺纹", "实体化", "间隙"]
sources:
  - title: "Autodesk Fusion · 孔参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/GUID-3A76B269-8C8D-437B-8F4A-85D0B2BBA492.htm"
  - title: "Autodesk Fusion · 螺纹参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/GUID-C37E8172-DE94-4EB0-AFE3-9D3172328441.htm"
  - title: "Autodesk Fusion · 在实体中创建孔。"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/GUID-0DFCBD4F-5130-4CC9-B1A7-23C88147752A.htm"
  - title: "Autodesk Fusion · Fusion 键盘快捷键参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# 孔口形式、间隙孔与实体化螺纹

按 **H** 打开**实体 → 创建 → 孔**。单孔用**在指定点处**并参照边定位。多孔用**从草图**，按住 **⌘**（Windows **Ctrl**）多选点。

- **孔类型**决定入口形状。**简单**无沉孔，**沉头孔**指定台阶直径与深度，**倒角孔**指定直径与锥顶夹角。

- 在**孔攻螺纹类型**下，**间隙**供紧固件穿过，**螺纹**定义内螺纹。孔深和螺纹深度分别控制。

![孔的剖面](./assets/controls.svg)

- 对已有圆柱面选**创建 → 螺纹**。设置**螺纹类型**、**尺寸**、**规格**和**类别**。取消**全长**可指定起始偏移和长度。

- 关闭**实体化**仅显示装饰螺纹。启用后生成真实螺旋几何形状，可随网格导出。单独提高网格精度无法导出装饰螺纹。
