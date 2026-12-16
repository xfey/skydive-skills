---
name: wps-office-sheets-workbook-batches
title: "按工作表数量或区间拆分工作簿"
description: "按每份表数、工作表区间或输出文件总数拆分。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "固定页数", "页面范围", "文档个数均分"]
sources:
  - title: "表格拆分合并功能使用指南"
    url: "https://help.wps.cn/c/wps-vip-service-hygn/2100068840685760514"
  - title: "WPS表格拆分表格功能使用指南"
    url: "https://help.wps.cn/c/et-bjyxz/2104459954395664386"
  - title: "Guide to Using the Split Sheet Feature in WPS Sheets on Mac"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2117537085630492674-guide-to-using-the-split-sheet-feature-in-wps-sheets-on-mac"
---

# 按工作表数量或区间拆分工作簿

表格中右键工作表标签，选 `拆分表格 > 拆分工作簿`。也可用 `开始 > 工作表 > 拆分表格`。此工具需会员。

1. 这里的拆分单位是按标签顺序排列的工作表。一张工作表即使打印成多页，也只算一张。

2. 选 **固定页数** 指定每份工作表数量。8 张表按每份 3 张拆分，得到 3、3、2 张的三个文件。

![固定页数 · 页面范围 · 文档个数均分](./assets/sheets-workbook-batches.svg)

3. **页面范围** 提取连续区间，第 3 至 5 张共三张工作表。要让指定工作表放在一起，可先调整标签顺序。

4. **文档个数均分** 固定输出文件数量。8 张表均分两份，每份 4 张。拆分后注意跨文件引用关系。
