---
name: bambu-studio-orient-face
title: "自动朝向与选择底面"
description: "比较自动朝向与手动指定贴板面。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["自动朝向", "选择底面", "旋转"]
sources:
  - title: "Bambu Lab Wiki · 选择底面"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/lay-on-face"
  - title: "Bambu Lab Wiki · 自动朝向"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/auto-orientation"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 自动朝向与选择底面

**准备 → 自动朝向**估算合适姿态。用盘边图标可只处理该盘。

- 选中模型按 **F**（**选择底面**，Windows/Linux 相同）。悬停查看候选平面，点击要贴板的一面。

- 所选面会平行于打印板。曲面的三角面很小，即使看似直立，首层接触面积也可能不足。

![接触面小 / F · 大面朝下](./assets/controls.svg)

- 用**旋转**（**R**）绕 Z 改变朝向，保持底面贴板。底面范围变化后重新摆放。

- 分别切片，对比首层孤岛、需要支撑的底面，以及受力方向与层间结合面的关系。
