---
name: power-bi-model-layouts
title: "模型关系图、布局与批量属性"
description: "单独查看一组相关表，并批量修改共同属性。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["模型视图", "布局", "模型资源管理器"]
sources:
  - title: "在 Power BI Desktop 中使用建模视图 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-modeling-view"
  - title: "使用模型资源管理器 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/model-explorer"
  - title: "Power BI Desktop 中的键盘快捷方式 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/desktop-accessibility-keyboard-shortcuts"
---

# 模型关系图、布局与批量属性

多个布局共用一个语义模型，关系修改对所有布局生效。

1. 在左侧打开**模型视图**。**所有表**显示完整关系图，点布局选项卡旁的 **+** 新建空白关系图。

2. 从**数据**窗格拖入事实表，右键单击表卡片 → **添加相关表**。把查找表排在事实表周围。

![构建局部布局](./assets/controls.svg)

3. 焦点在表卡片时用 `Ctrl+Alt+R` 转到关系线。用 `Tab` 切换关系线，再按 `Ctrl+Alt+R` 沿线移到相邻表。

4. 按住 `Ctrl` 多选列，在**属性**中批量修改共同设置。隐藏键列后，报表字段列表不再显示它们，关系仍有效。

5. 将**数据**窗格切到**模型**，打开**模型资源管理器**。展开关系或度量值即可定位对象，不受卡片布局限制。
