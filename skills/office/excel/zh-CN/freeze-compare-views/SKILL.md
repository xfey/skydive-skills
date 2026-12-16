---
name: excel-freeze-compare-views
title: "冻结窗格与自定义视图：行列锁定及筛选布局"
description: "按活动单元格同时冻结行列，在 Windows 版保存隐藏行列及筛选设置。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [冻结窗格, 自定义视图, 筛选, 隐藏列]
sources:
  - title: "冻结窗格以锁定行和列 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/get-started/freeze-panes-to-lock-rows-and-columns"
  - title: "在 Excel for Mac 中冻结窗格以锁定首行或首列 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/freeze-panes-to-lock-the-first-row-or-column-in-excel-for-mac"
  - title: "创建、应用或删除自定义视图 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/create-apply-or-delete-a-custom-view"
  - title: "Freeze Panes in Excel - Complete Tutorial"
    url: "https://www.excel-easy.com/examples/freeze-panes.html"
---

# 冻结窗格与自定义视图：行列锁定及筛选布局

冻结窗格以活动单元格为滚动区域起点，自定义视图保存显示和筛选设置。先选 `视图 > 普通` 再设置冻结边界。

1. 已有冻结时选 `视图 > 冻结窗格 > 取消冻结窗格`。Mac 在 **视图** 中点 **取消冻结窗格**。

2. 选 **C3**。Windows 选 `视图 > 冻结窗格 > 冻结窗格`，Mac 选 `视图 > 冻结窗格`。冻结范围为上方两行和左侧两列。
3. Windows 的 **自定义视图** 要求整个工作簿都没有 Excel 表格，包括其他工作表。选中从第 2 行开始的区域，点 `数据 > 筛选`。

![C3 为滚动区域的左上角](./assets/freeze-compare-views.svg)

4. 点 `视图 > 自定义视图 > 添加`，勾选 **隐藏行、列及筛选设置**，保存为 **完整**。需要联动页面设置时才勾选 **打印设置**。

5. 筛选字段并隐藏一列，再添加第二个视图。选原视图并点 **显示** 可恢复布局。云端协作时，用 **工作表视图** 保持各自的筛选状态。
