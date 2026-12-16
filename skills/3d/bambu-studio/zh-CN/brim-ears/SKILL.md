---
name: bambu-studio-brim-ears
title: "内外 Brim 与耳状 Brim"
description: "沿轮廓扩展附着面，或只在指定角落加防翘圆片。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["其他", "Brim类型", "自动", "无brim", "仅外侧", "仅内侧"]
sources:
  - title: "Bambu Lab Wiki · Brim"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/auto-brim"
  - title: "Bambu Lab Wiki · 耳状Brim"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/brim-ears"
  - title: "BambuStudio · GLGizmoBrimEars.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Gizmos/GLGizmoBrimEars.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 内外 Brim 与耳状 Brim

**准备 → 工艺 → 其他 → Brim类型**。**自动**按几何与材料选择覆盖范围，**无brim**取消周边延伸。

- **仅外侧**向外扩展，**仅内侧**在首层孔内加线，**内侧和外侧**兼顾两处，可能挤满小孔。

- 增加 **Brim宽度**可扩大接触。增大 **Brim与模型的间隙**更易拆，但对翘边的拉力会减弱。

![仅外侧 / 耳状Brim](./assets/controls.svg)

- 局部防翘选**绘制**，选中模型 → **耳状Brim**（三平台 **E**）。设 **Brim 直径**，左键点角落加圆片，右键删除。

- **自动生成点**选择小于**最大角度**的角。增大**检测半径**简化轮廓，通常减少圆片数量。查看首层是否接触。
