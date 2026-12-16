---
name: gws-named-ranges
title: "命名范围与引用调整"
description: "给区域命名，在边栏统一调整相关公式引用的位置。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Google 表格", "命名范围", "引用"]
sources:
  - title: "给单元格范围命名"
    url: "https://support.google.com/docs/answer/63175?hl=zh-Hans"
---

# 命名范围与引用调整

**Google 表格 → 选中单元格 → 数据 → 命名的范围**

- 选择 B2:B50，在边栏输入 `unit_cost`，核对网格图标旁的工作表和范围，再点“完成”。

- 名称限 1 到 250 个字符，可用字母、数字和下划线。不能包含空格，不能以数字、TRUE 或 FALSE 开头，也不能写成 A1 或 R1C1。

- 在同文件的另一张工作表输入 `=AVERAGE(unit_cost)`。名称不加引号，表格才会将其解析为范围。

![B2:B50 → 原范围 · unit_cost → 名称不变 · B2:B100 → 扩大范围](./assets/diagram.svg)

- 从左上角名称框的下拉菜单跳转到命名区域。选“管理已命名的范围”可重新打开边栏。

- 点“修改”，用范围选择器将 B2:B50 改为 B2:B100，再点“完成”。所有使用该名称的公式都会引用新范围。

- 移除名称会保留数据，但依赖该名称的公式会失效。先替换相关引用，再点“删除范围 → 移除”。
