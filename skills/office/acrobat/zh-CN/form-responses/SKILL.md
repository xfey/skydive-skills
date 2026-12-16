---
name: acrobat-form-responses
title: "分发表单、跟踪响应与合并 CSV 数据"
description: "跟踪已分发的表单，把分散的响应汇总为电子表格。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["分发", "跟踪", "将数据文件合并到电子表格中", "CSV"]
sources:
  - title: "跟踪共享的 PDF 表单"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/work-with-pdf-forms/share-forms/track-forms.html"
  - title: "收集和管理 PDF 表单数据"
    url: "https://helpx.adobe.com/cn/acrobat/using/collecting-pdf-form-data.html"
---

# 分发表单、跟踪响应与合并 CSV 数据

跟踪已分发的表单，把分散的响应汇总为电子表格。

1. 在`所有工具 > 准备表单`保存模板，使用桌面分发流程中的**分发**。选电子邮件或可用的内部服务器，设收件人和收集方式。仅供查看的共享链接不生成响应文件。

2. 选**选项 > 跟踪已发送表单的状态**。在**跟踪 > 表单 > 已分发**中选表单。**查看响应**打开合集，**添加收件人**沿用本次分发。

![已分发表单 → 同一字段结构 · 响应 → A.fdf + B.fdf · 电子表格 → 2 行 · CSV](./assets/form-responses.svg)

3. 打开返回的表单时可选**添加到现有的响应文件**或**创建新的响应文件**。响应文件为 PDF 包时，用其中的**导出数据**一次导出所收集的记录。

4. 零散回复选**准备表单 > 选项 > 将数据文件合并到电子表格中 > 添加文件**。加入已填写的表单或数据文件，点**导出**保存 CSV。字段名决定列，改名可能使同一数据分成两列。
