---
name: excel-workday-custom-calendar
title: "WORKDAY.INTL and NETWORKDAYS.INTL with custom work calendars"
description: "Define a weekend mask, exclude holidays and handle irregular working weekends with a date list."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [WORKDAY.INTL, NETWORKDAYS.INTL, holidays, deadlines]
sources:
  - title: "WORKDAY.INTL function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/workday-intl-function"
  - title: "NETWORKDAYS.INTL function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/networkdays-intl-function"
  - title: "Excel WORKDAY.INTL 函数 - 懒人Excel"
    url: "https://www.lanrenexcel.com/excel-workday-intl-function/"
---

# WORKDAY.INTL and NETWORKDAYS.INTL with custom work calendars

WORKDAY.INTL offsets a start date by working days. NETWORKDAYS.INTL counts eligible dates including both endpoints. Use A2 for the start date and B2 for a positive integer offset.

1. In F1 type `'0000001`. The apostrophe preserves seven digits as text. Positions run Monday to Sunday, with 1 for a day off.

2. Put actual holiday dates in H2:H8. A holiday on an existing rest day is excluded only once.
3. In C2 use `=WORKDAY.INTL(A2,B2,$F$1,$H$2:$H$8)`. Choose `Home > Number Format > Short Date` if a serial number appears.

![A Sunday mask and a Monday holiday both exclude dates](./assets/workday-custom-calendar.svg)

4. Check with `=NETWORKDAYS.INTL(A2+1,C2,$F$1,$H$2:$H$8)` in D2. Both endpoints count, so start one day later.

5. For irregular make-up weekends use a sorted list of actual working dates in K2:K400 and `=INDEX(FILTER($K$2:$K$400,$K$2:$K$400>A2),B2)`.
