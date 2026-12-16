---
name: excel-workday-custom-calendar
title: "WORKDAY.INTL 与 NETWORKDAYS.INTL：自定义工作日历"
description: "用七位掩码自定义周末，排除节假日，用实际工作日清单处理调休补班。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [WORKDAY.INTL, NETWORKDAYS.INTL, 调休, 工作日]
sources:
  - title: "WORKDAY.INTL 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/workday-intl-function"
  - title: "NETWORKDAYS.INTL 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/networkdays-intl-function"
  - title: "Excel WORKDAY.INTL 函数 - 懒人Excel"
    url: "https://www.lanrenexcel.com/excel-workday-intl-function/"
---

# WORKDAY.INTL 与 NETWORKDAYS.INTL：自定义工作日历

WORKDAY.INTL 从起始日按工作日偏移，NETWORKDAYS.INTL 统计包含首尾日期的工作日数。A2 放起始日，B2 放正整数偏移量。

1. F1 输入 `'0000001`，用英文单引号保留七位文本。从周一排到周日，1 代表休息日。

2. H2:H8 放实际放假日期。节假日和休息日重叠时只扣一次。
3. C2 输入 `=WORKDAY.INTL(A2,B2,$F$1,$H$2:$H$8)`。若显示序列号，在 `开始 > 数字格式` 选 **短日期**。

![周日掩码和周一假期分别扣除一天](./assets/workday-custom-calendar.svg)

4. D2 用 `=NETWORKDAYS.INTL(A2+1,C2,$F$1,$H$2:$H$8)` 核算。该函数包含首尾两日，因此从次日算起。

5. 遇到周末补班，将实际工作日按升序列在 K2:K400，用 `=INDEX(FILTER($K$2:$K$400,$K$2:$K$400>A2),B2)` 取第 B2 个工作日。
