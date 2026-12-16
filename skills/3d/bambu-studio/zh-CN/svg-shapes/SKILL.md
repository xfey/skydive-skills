---
name: bambu-studio-svg-shapes
title: "SVG 浮雕、镂空与表面投影"
description: "缩放矢量轮廓，贴合曲面并切换零件用途。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["添加零件", "SVG", "添加svg零件", "编辑SVG", "深度", "使用表面"]
sources:
  - title: "Bambu Lab Wiki · Bambu Studio 工具栏"
    url: "https://wiki.bambulab.com/zh/bambu-studio/skills"
  - title: "BambuStudio · GLGizmoSVG.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Gizmos/GLGizmoSVG.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# SVG 浮雕、镂空与表面投影

在**准备**右键模型，选**添加零件 → SVG**，有**添加svg零件**时可直接用。选择含闭合填充轮廓的本地 SVG。

- 若导入时丢失细描边或文字，先在源文件中转成轮廓。导入后查看内部孔洞。

- 选子零件 → **编辑SVG**。改宽高前锁定宽高比。**深度**沿浮雕方向起作用。

![平面轮廓 / 使用表面](./assets/controls.svg)

- 启用**使用表面**贴合曲面。调节距离使浮雕各处都与父对象相交，尤其注意两端。

- **操作 → 合并**增加实体，**负零件**扣除实体，**修改器**只影响交叠区的参数。切到最窄开口检查细节。
