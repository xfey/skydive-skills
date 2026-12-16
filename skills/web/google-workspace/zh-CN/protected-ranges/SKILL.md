---
name: gws-protected-ranges
title: "保护范围与工作表例外区域"
description: "选择仅警告或限定编辑人员，在受保护的工作表上留出可填区域。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Google 表格", "保护范围", "权限"]
sources:
  - title: "保护、隐藏和编辑工作表"
    url: "https://support.google.com/docs/answer/1218656?hl=zh-Hans"
---

# 保护范围与工作表例外区域

**Google 表格 → 数据 → 保护工作表和范围 → 添加工作表或范围**

- 选“范围”，用网格选择器指定公式区域，如 `Summary!C2:C100`。填写保护说明。

- 保护整张工作表时选“工作表”，选定名称后勾选“特定单元格除外”。列出可填写区域，如 `A2:B100`。

- 点“设置权限 → 修改此范围时显示警告”可要求确认。编辑者确认后仍可修改。

![警告 → 确认后可编辑 · 限制 → 指定编辑者 · 工作表例外 → 开放输入区](./assets/diagram.svg)

- 选“限制可以修改此范围的人员 → 只限您自己”或“自定义”可限定编辑人员。所有者保留权限。点“完成”。

- 在边栏打开已有条目，点“更改权限”。这里添加人员不会授予文件级编辑权限。

- 保护后数据仍可查看和复制。编辑者也能重新显示隐藏的工作表。Office 文件缺少保护菜单时，先转换为 Google 表格。
