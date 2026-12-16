---
name: power-bi-mobile-layout
title: "移动布局与独立格式设置"
description: "在手机画布重新排布已有视觉对象，单独调整格式属性。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["移动布局", "页面视觉对象", "格式"]
sources:
  - title: "Power BI 中的移动布局视图 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/power-bi-create-mobile-optimized-report-mobile-layout-view"
  - title: "优化视觉对象格式设置 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/power-bi-create-mobile-optimized-report-format-visuals"
---

# 移动布局与独立格式设置

报表页可另设竖屏布局，两套布局共用视觉对象定义。

1. 在目标页选**视图 → 移动布局**，切换到手机画布与**页面视觉对象**列表。

2. 从列表拖入已有视觉对象，或用自动布局起步。用手柄调整卡片尺寸，按阅读顺序纵向排列图表。

![相同对象的两套布局](./assets/controls.svg)

3. 在移动画布选图表，调整字号或图例位置。改动某个属性只会解除该属性与桌面格式的同步。

4. 放弃移动端单独设置后即可重新继承桌面当前值。其余关联属性继续随桌面端修改。

5. 从移动画布移除对象会保留桌面原图。不同报表页分别设置移动布局。
