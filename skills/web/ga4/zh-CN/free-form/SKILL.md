---
name: ga4-free-form
title: "自由形式表格与标签设置"
description: "在变量中导入字段，为交叉表设置行列与局部过滤条件。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["探索", "自由形式", "变量 / 标签设置"]
sources:
  - title: "自由形式探索"
    url: "https://support.google.com/analytics/answer/9327972?hl=zh-Hans"
  - title: "“探索”工具使用入门"
    url: "https://support.google.com/analytics/answer/7579450?hl=zh-Hans"
---

# 自由形式表格与标签设置

**探索 → 自由形式 → 变量 / 标签设置**

1. 在**变量**中设置日期。点维度旁的 **+**，勾选国家/地区和设备类别，点**导入**。另从指标中导入会话数。

2. 变量供整份探索使用。**标签设置**（部分界面为**设置**）将变量分配给当前标签页。仅导入变量不会改变画布。

3. 选**表格**。将国家/地区拖到**行**，设备类别拖到**列**，会话数拖到**值**。点击指标列头排序。

![行 → 国家/地区 → 日本 · 列 → 设备类别 → 移动设备 · 值 → 会话数 → 240](./assets/free-form.svg)

4. 调整起始行、显示行数和单元格类型（条形图、纯文本或热图）。开启嵌套行可分层查看。表格最多支持五个行维度、两个列维度和十个指标。

5. 将维度拖到**过滤器**，选运算符和值并**应用**。多个过滤条件按“且”组合。可先复制标签页保留未过滤视图。
