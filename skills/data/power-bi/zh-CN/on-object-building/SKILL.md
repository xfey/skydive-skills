---
name: power-bi-on-object-building
title: "对象内交互与字段分配"
description: "在自动建议图表与手动指定轴、图例和值之间切换。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["对象内交互", "可视化效果", "字段区域"]
sources:
  - title: "在报表中对可视化对象使用对象内交互（预览） | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/power-bi-on-object-interaction"
  - title: "Power BI Desktop 入门 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/fundamentals/desktop-getting-started"
  - title: "Power BI Desktop 中的键盘快捷方式 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/desktop-accessibility-keyboard-shortcuts"
---

# 对象内交互与字段分配

对象内交互将生成和格式控件放到所选视觉对象旁。

1. 若版本提供此预览功能，在**文件 → 选项和设置 → 选项 → 预览功能**启用**对象内交互**并重启 Desktop。

2. 从功能区插入图表，或将**数据**窗格字段拖到空白画布。传统窗格布局可在**可视化效果**中选图表。

![柱形图字段分配](./assets/controls.svg)

3. 用**生成视觉对象 → 添加数据**。关闭**建议类型**以展开字段区域，添加字段时保留已选图表类型。

4. 柱形图将类别放在 X 轴，度量值放在 Y 轴，系列字段放在**图例**。在各区域间移动字段即可改变用途。

5. 双击视觉对象进入格式模式，选中子元素或双击标题编辑文本，按 `Enter` 确认。
