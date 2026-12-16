---
name: libreoffice-calc-database-ranges
title: "数据库区域与已保存操作"
description: "定义带标题的记录区域，重新应用其排序和筛选设置。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "数据库区域", "定义区域", "更新区域"]
sources:
  - title: "定义数据库区域"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/database_define.html"
  - title: "定义数据库范围"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/12010000.html"
  - title: "刷新区域"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/12100000.html"
---

# 数据库区域与已保存操作

选中含列标题的矩形区域，选择`数据 > 定义区域`。

1. 输入名称，检查工作表与边界地址。指定包含列标签，让首行提供字段名。

2. 添加定义。用`数据 > 选择区域`重新选中，再应用排序、筛选或分类汇总。

![标题 · 数据库区域 · 更新](./assets/calc-database-ranges.svg)

3. 用`数据 > 更新区域`刷新导入并重新应用已保存的操作。新增行超出范围时修改区域定义。

4. 公式别名或表达式使用`工作表 > 命名区域与表达式`。数据库区域还能保存记录操作。
