---
name: bambu-studio-ironing
title: "熨烫范围、流量与间距"
description: "平整外露水平面，控制积料与额外耗时。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["质量", "熨烫", "熨烫类型", "顶面", "最顶面", "所有实心层"]
sources:
  - title: "Bambu Lab Wiki · 熨烫功能"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/parameter/ironing"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 熨烫范围、流量与间距

**准备 → 工艺 → 质量 → 熨烫 → 熨烫类型**在实心区域增加密集的低流量修整路径。

- **顶面**包括不同高度的外露平台。**最顶面**只处理最高顶面。**所有实心层**也会增加内部走线。

- 选**熨烫模式**和**熨烫间距**。同样宽度内间距减半，平行走线数约翻倍。

![顶面 / 最顶面](./assets/controls.svg)

- 沟槽未填满时小幅增加**熨烫流量**，末端积料则降低。增大**熨烫内缩**使路径远离边缘。

- **熨烫速度**与顶面速度分开设置。在**预览 → 走线类型**单看**熨烫**，确认处理了哪些平台。
