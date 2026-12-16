---
name: wps-office-sheets-refresh
title: "外部数据刷新与链接范围"
description: "指定刷新时机，控制外部数据增长时相邻单元格的移动方式。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "全部刷新", "打开时", "定时刷新", "插入整行"]
sources:
  - title: "WPS表格导入数据功能使用指南"
    url: "https://help.wps.cn/c/et-dyyfx/2104459973991452673"
  - title: "WPS表格数据区域属性功能使用指南"
    url: "https://help.wps.cn/c/et-dyyfx/2104459974255693826"
  - title: "Guide to Importing Data in WPS Sheets on Mac"
    url: "https://help.wps.com/c/wps-sheets-import-analysis/2120360702097833986-guide-to-importing-data-in-wps-sheets-on-mac"
---

# 外部数据刷新与链接范围

在表格中选中已连接的单元格，打开 `数据 > 获取数据 > 数据区域属性`。普通粘贴区域没有刷新属性。

1. Windows 版可用 `获取数据 > 自网站链接`。Mac 版支持文件导入，目前不支持网站数据链接。

2. 勾选 **打开文件时刷新数据** 可在每次打开时获取源数据。打开期间需要持续更新时用定时刷新。

![打开时 · 定时刷新 · 插入整行](./assets/sheets-refresh.svg)

3. 结果增加时，插入单元格只推移对应区域，插入整行会连带移动旁边列。覆盖模式则需给结果留足空间。

4. 用 `数据 > 全部刷新` 立即更新。源文件移动后先修正路径。**编辑链接 > 断开链接** 会停止后续联动。
