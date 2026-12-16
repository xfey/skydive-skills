---
name: tableau-interpreter-metadata
title: "数据解释器与元数据检查"
description: "从文件中识别子表，调整检测范围，在建视图前修正推断的数据类型。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["数据解释器", "子表", "数据类型"]
sources:
  - title: "Tableau · 使用数据解释器清理您的数据"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/data_interpreter.htm"
  - title: "Tableau · “数据源”页面"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/environment_datasource_page.htm"
  - title: "Tableau · 数据类型"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/datafields_typesandroles_datatypes.htm"
---

# 数据解释器与元数据检查

数据解释器可跳过标题行、页脚和空单元格，源文件保持原样。

1. 连接支持的电子表格，在**数据源**页左侧选中**使用 Data Interpreter**。设置作用于该连接中的表。

2. 单击**查看结果**，对照结果工作簿的图例识别表头、数据及被忽略的单元格。

![原始工作表 · 识别范围 · 元数据](./assets/controls.svg)

3. 把识别出的子表拖到画布。若范围包含合计行，用**编辑找到的表**调整起止单元格。

4. 切到元数据网格对照源列名和字段名。提取前单击类型图标，将编码设为**字符串**，时间戳设为**日期和时间**。
