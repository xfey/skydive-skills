---
name: power-bi-folder-combine
title: "文件夹合并与自动生成的函数"
description: "先筛选文件列表，再编辑逐个处理二进制文件的示例转换。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["Power Query", "文件夹", "合并文件", "自定义函数"]
sources:
  - title: "在 Power BI Desktop 中合并文件（二进制文件） | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-combine-binaries"
  - title: "合并文件概述 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-query/combine-files-overview"
---

# 文件夹合并与自动生成的函数

文件夹连接器为每个文件返回一行，合并时对保留的每个二进制值调用函数。

1. 选**获取数据 → 文件 → 文件夹 → 连接**，输入路径后选**转换数据**。

2. 合并前筛选 `Extension` 和 `Folder Path`，排除临时文件及无关子目录。

![从二进制内容到明细行](./assets/controls.svg)

3. 点 `Content` 列头的合并图标。在**合并文件**中选有代表性的文件，工作簿还需指定共同的工作表或表。

4. 在生成的示例查询中提升标题、清理空格并转换类型。关联函数逐个接收文件的二进制内容。

5. 在文件夹查询中展开时保留文件名。示例结构变化后，重新查看展开列清单及后续类型转换步骤。
