---
name: excel-utf8-csv-identifiers
title: "UTF-8 CSV 导入：字符编码与文本列类型"
description: "指定文件编码并控制类型检测，保留中文、前导零和超过 15 位的编号。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [UTF-8, CSV, Power Query, 前导零, 中文乱码]
sources:
  - title: "在 Excel 中正确打开 CSV UTF-8 文件 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/opening-csv-utf-8-files-correctly-in-excel"
  - title: "保留前导零和大数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/keeping-leading-zeros-and-large-numbers"
  - title: "在 Excel for Mac 中导入和形状数据 (Power Query) | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/import-and-shape-data-in-excel-for-mac-power-query"
---

# UTF-8 CSV 导入：字符编码与文本列类型

CSV 不保存 Excel 列类型。以 `00107,杭州,123456789012345678` 为例，两列编号应在自动转换前指定为文本。已舍入的数字即使转为文本也无法恢复原值。

1. Windows 选 `数据 > 获取数据 > 自文件 > 从文本/CSV`，Mac 选 `数据 > 获取数据 (Power Query) > 文本/CSV`。

2. **文件原点** 选 **65001: Unicode (UTF-8)**，**分隔符** 选 **逗号**。预览中“杭州”应单独占一列。
3. 若有 **数据类型检测**，选 **不检测数据类型**，点 **转换数据**。

![编码决定汉字，类型决定编号](./assets/utf8-csv-identifiers.svg)

4. 若 **应用的步骤** 中有自动生成的 **更改的类型**，先删除。将两列编号分别设为 `转换 > 数据类型 > 文本`，金额列另设数值类型。

5. 选 `开始 > 关闭并上载`。用 `=LEN(C2)` 检查编号长度，应为 18。UTF-8 BOM 可帮助直接打开时识别编码，编号仍应按文本导入。
