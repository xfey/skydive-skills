---
name: tableau-dashboard-buttons
title: "显示/隐藏按钮与导航对象"
description: "切换整个容器的可见性，或直接导航而无需选择数据标记。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["显示/隐藏", "导航", "容器"]
sources:
  - title: "Tableau · 创建仪表板"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/dashboards_create.htm"
  - title: "Tableau · 设置仪表板大小和布局"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/dashboards_organize_floatingandtiled.htm"
  - title: "Tableau · 使用动态区域可见性"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/dynamic_zone_visibility.htm"
---

# 显示/隐藏按钮与导航对象

显示/隐藏按钮控制仪表板对象，导航按钮打开另一张工作表、仪表板或故事。

1. 将相关控件放到一个布局容器中。通过**布局 → 项目分层结构**选中容器，从菜单选**添加显示/隐藏按钮**。

2. 按钮放在目标以外。打开**编辑按钮**，确认**要显示/隐藏的仪表板项**，分别设置显示和隐藏状态的按钮外观。

![显示 · 隐藏 · 导航](./assets/controls.svg)

3. 导航时从**对象**拖入**导航**。在**编辑按钮 → 导航到**选择目标，设置文本或图像样式及工具提示。

4. 制作时按 `⌥` 单击（Windows 按 `Alt` 单击）激活任一按钮，发布后普通单击即可。隐藏浮动容器会露出下方视图。
