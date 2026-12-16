---
name: bambu-studio-text-shape
title: "凸字、凹字与平面文字"
description: "控制字体、曲面环绕与字形相交方式。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["文本形状", "输入文本", "字体大小", "文字间距", "角度", "模式"]
sources:
  - title: "Bambu Lab Wiki · 文本形状"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/3d-text"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 凸字、凹字与平面文字

在**准备**选模型，打开**文本形状**（三平台 **T**）。在**输入文本**填写内容，选字体，再拖到目标面。

- 设**字体大小**、**文字间距**与**角度**。细笔画要容下一条走线，字内空隙也要能保留。

- **模式 → 未环绕**生成平面文字，**环绕表面**沿曲面贴合。长文本要查看两端是否脱离或变形。

![零件 · 凸字 / 负零件 · 凹字](./assets/controls.svg)

- 选**操作 → 零件**生成凸字。用**厚度**控制凸起，**内嵌深度**控制交叠。**负零件**扣除相交体积形成凹字。

- 平面文字选**修改器**，让字形穿过表皮，在对应行按数字分配另一种耗材。在**预览**中检查着色路径。
