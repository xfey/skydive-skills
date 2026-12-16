---
name: bambu-studio-support-paint
title: "支撑绘制与角度限制填充"
description: "在相连面片上绘制强制与屏蔽区域，处理隐藏面。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["支撑绘制", "强制支撑", "屏蔽支撑", "Shift + 左键", "填充", "智能填充角度"]
sources:
  - title: "Bambu Lab Wiki · 支撑绘制"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/support-painting"
  - title: "BambuStudio · GLGizmoFdmSupports.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Gizmos/GLGizmoFdmSupports.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 支撑绘制与角度限制填充

**准备 → 选中对象 → 支撑绘制**（三平台 **L**）。开启支撑后，选手动类型以绘制为主，或选自动类型修正识别结果。

- 左键拖动**强制支撑**，右键拖动**屏蔽支撑**。**Shift + 左键**擦掉任一标记，恢复原规则。

- **圆**只画可见面片，**球**也覆盖体积内的隐藏面。薄壁处转到背面检查是否误画。

![强制支撑 / 屏蔽支撑](./assets/controls.svg)

- **填充**沿相连面扩展。降低**智能填充角度**可在较缓折线处停止。**缝隙填充**将遗漏小区并入邻近标记。

- 设置**高亮悬空区域**，勾**仅对悬空区生效**限制笔触。重新切片看实际分支，树枝仍可能经过屏蔽面下方。
