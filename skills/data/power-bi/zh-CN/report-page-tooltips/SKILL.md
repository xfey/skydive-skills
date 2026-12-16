---
name: power-bi-report-page-tooltips
title: "报表工具提示页与字段匹配"
description: "设计紧凑的悬停页面，设置自动匹配或手动指定。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["报表工具提示", "工具提示字段", "悬停"]
sources:
  - title: "在 Power BI 中创建报表工具提示 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/desktop-tooltips"
  - title: "Power BI Desktop 中的键盘快捷方式 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/desktop-accessibility-keyboard-shortcuts"
---

# 报表工具提示页与字段匹配

报表工具提示在悬停数据点的筛选上下文中呈现另一个页面。

1. 点 **+** 新建页，选空白画布 → **格式 → 画布设置**，选择**工具提示**尺寸模板。

2. 在**页面信息**中命名并开启**工具提示**。按实际大小查看布局，适应页面会放大小画布。

![悬停上下文](./assets/controls.svg)

3. 添加紧凑图表或卡片，把匹配字段放入**工具提示字段**，使用该字段的视觉对象即可自动关联。

4. 手动指定时选来源视觉对象 → **格式 → 工具提示 → 页面**，选择目标页。切回**自动**即可恢复字段匹配。

5. 悬停数据点，或在键盘聚焦时用 `Ctrl+H` 切换。工具提示内容无法滚动或选择，需要交互的明细可放在钻取页。
