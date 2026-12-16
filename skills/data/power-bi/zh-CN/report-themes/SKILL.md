---
name: power-bi-report-themes
title: "JSON 报表主题与视觉对象局部格式"
description: "迁移调色板和样式默认值，让单独修改的属性重新继承主题。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["报表主题", "JSON", "dataColors", "visualStyles"]
sources:
  - title: "在 Power BI 中使用报表主题 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/desktop-report-themes"
---

# JSON 报表主题与视觉对象局部格式

主题提供全报表默认值。局部格式优先，可能遮盖主题更改。

1. 在**设计**功能区的**主题**库选择主题，用**自定义主题**调整颜色、文本和页面默认值。

2. 选**设计 → 下载主题**保存 JSON。创建变体时为 `name` 指定不同的名称。

![dataColors 中的系列顺序](./assets/controls.svg)

3. 最小调色板可写为 `{"name":"Contrast","dataColors":["#43B9AD","#F2C811","#739EEB"]}`。数组顺序决定系列默认配色顺序。

4. 选**设计 → 导入主题**并指定 `.json` 文件。若验证失败，检查属性名、值类型和 `visualStyles` 嵌套层级。

5. 手工指定过颜色的视觉对象可将对应格式属性**重置为默认值**，重新继承主题值。
