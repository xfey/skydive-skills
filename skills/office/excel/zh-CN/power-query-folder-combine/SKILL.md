---
name: excel-power-query-folder-combine
title: "Power Query：从文件夹合并文件与转换示例文件"
description: "先筛选文件清单，再编辑共用的示例转换，刷新时保留每行来源文件名。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [windows]
tags: [Power Query, 从文件夹, 合并文件, 示例文件, 刷新]
sources:
  - title: "从包含多个文件的文件夹导入数据 (Power Query) | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/import-data-from-a-folder-with-multiple-files-power-query"
  - title: "在 Excel for Mac 中导入和形状数据 (Power Query) | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/import-and-shape-data-in-excel-for-mac-power-query"
---

# Power Query：从文件夹合并文件与转换示例文件

Windows 的 **从文件夹** 连接器会列出子文件夹内的文件。示例中的 .xlsx 文件都含有名为 **数据集** 的表格，列名一致。输出工作簿放在源目录之外。

1. 选 `数据 > 获取数据 > 自文件 > 从文件夹`，定位文件夹，点 **转换数据**，先检查文件列表。

2. 筛选 **Extension**，只留 .xlsx。排除名称以波浪号开头的临时文件。若子文件夹存有旧版，按 **Folder Path** 限定目录。
3. 点 **Content** 列头的合并图标。在 **合并文件** 中选一份有代表性的 **示例文件**，选中数据集表，确定。

![一套示例转换应用到全部文件](./assets/folder.svg)

4. 在 **转换示例文件** 查询中筛掉键值为空的行。回到合并结果，保留 **Source.Name**，将金额设为 **小数**。

5. 点 `开始 > 关闭并上载`。放入下月文件后选 `数据 > 全部刷新`。文件夹连接在 Windows 上创建，Microsoft 365 Mac 版取得相应路径的访问权限后可刷新。

![示例文件的筛选步骤逐个应用](./assets/power-query-folder-combine.svg)
