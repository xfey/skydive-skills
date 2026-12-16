---
name: power-bi-dynamic-text
title: "动态标题与智能叙述中的值"
description: "将视觉对象标题与可编辑叙述绑定到响应筛选的度量值。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["动态标题", "智能叙述", "SELECTEDVALUE"]
sources:
  - title: "创建基于表达式的标题和副标题 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/desktop-conditional-format-visual-titles"
  - title: "创建智能叙述摘要 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/visuals/power-bi-visualization-smart-narrative"
---

# 动态标题与智能叙述中的值

标题标识当前视觉对象的范围，自定义叙述可在文字中插入动态值。

1. 创建文本度量值，如 `Caption = "组别 · " & SELECTEDVALUE(Dim[Group], "多项或无")`。无值或多值时使用备用文本。

2. 选视觉对象 → **格式 → 常规 → 标题**。开启后点标题文本旁的 **fx**，选择该文本度量值。

![同一筛选上下文的两种文本输出](./assets/controls.svg)

3. 页面摘要可点空白画布 → **可视化效果 → 叙事 → 自定义**。只概括一个对象时右键单击该对象 → **汇总**。

4. 在叙述编辑器定位光标 → **值**。在**数据**中选择字段或度量值，指定汇总方式并命名保存。

5. 为插入值设置小数位。筛选变化会更新绑定值，手工输入的说明保持不变。
