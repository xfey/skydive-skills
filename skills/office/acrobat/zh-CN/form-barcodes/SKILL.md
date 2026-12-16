---
name: acrobat-form-barcodes
title: "条形码字段与表单值编码"
description: "指定印刷表单条形码包含的字段、数据格式和纠错级别。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["条形码", "编码方法", "PDF417", "QR 代码", "数据矩阵"]
sources:
  - title: "添加和测试条形码字段"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/work-with-pdf-forms/insert-barcodes/add-barcode-fields.html"
  - title: "字段特定属性"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/work-with-pdf-forms/customize-form-fields/field-properties.html"
  - title: "条形码概述"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/work-with-pdf-forms/insert-barcodes/barcodes.html"
---

# 条形码字段与表单值编码

指定印刷表单条形码包含的字段、数据格式和纠错级别。

1. 选`所有工具 > 准备表单 > 条形码`并拖出区域。切到**选择**，双击字段打开**值**。在**首选项 > 表单**启用**自动计算字段值**以便刷新。

2. 在**编码方法**选 XML 保留名称和值，或选**制表符分隔**生成紧凑的有序数据。用**选取**指定输入字段。之后新增的字段须手动补选。

![选取字段 → ID + Qty · 编码方法 → XML 或制表符 · 符号 → QR 或 PDF417](./assets/form-barcodes.svg)

3. 在**选项 > 符号**选 PDF417、QR 代码或数据矩阵，按采集方式设**解码条件**。PDF417 或 QR 的纠错级别越高，容纳相同数据就越占空间。

4. 点**预览**，填入预计最长的内容。条码变灰可能表示溢出。扩大字段或减少编码项，用目标设备读取打印出的条码。保存模板前点**更多 > 清除表单**。
