---
name: bambu-studio-assemble
title: "点对点与面对面装配"
description: "控制零件间距、面向与中心重合关系。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["装配", "组合", "点和点装配", "Shift", "面和面装配", "平行"]
sources:
  - title: "Bambu Lab Wiki · 装配工具"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/assemble"
  - title: "BambuStudio · GLGizmoAssembly.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Gizmos/GLGizmoAssembly.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 点对点与面对面装配

选两个组件，打开**准备 → 装配**（三平台 **Y**）。需要自由调节 Z 时，先多选对象，右键**组合**后再打开工具。

- 选**点和点装配**。按住 **Shift** 在两个组件上各取一点，输入所需距离。

- 选**面和面装配**，各点一个平面。窄倒角的法向可能与相邻大面不同。

![点间距 / 平行面](./assets/controls.svg)

- 用**平行**对齐平面并设间距。**中心重合**使两面中心贴合。

- **通过面2翻转**改变第二个组件的方向。移动父对象前从背面查看是否意外穿插。
