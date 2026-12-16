---
name: bambu-studio-step-import
title: "STEP 网格精度与装配位置"
description: "将 CAD 曲面转为切片网格时平衡弦高误差与三角形数量。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: [".step", ".stp", "线偏转值", "角偏转值", "偏好设置"]
sources:
  - title: "Bambu Lab Wiki · STEP格式"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/step"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# STEP 网格精度与装配位置

把 **.step** 或 **.stp** 拖到**准备**。Studio 会先将 CAD 曲面转成三角网格再切片。

- 减小**线偏转值**可缩小曲线与弦之间允许的距离。半径很大的圆弧看似平坦，也可能需要细分。

- 减小**角偏转值**可限制相邻线段的角度变化。小半径弯曲处面数增加，内存占用也会上升。

![粗网格 / 减小偏转值](./assets/controls.svg)

- 俯视圆边，若网格仍有明显折线，调小偏转值重新导入。降低层高只会提高 Z 向采样精度。

- 导入装配体后，即使对象分散在多盘，也可切至装配体视图查看原始相对位置。隐藏的导入对话框可在**偏好设置**中恢复。
