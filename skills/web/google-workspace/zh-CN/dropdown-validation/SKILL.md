---
name: gws-dropdown-validation
title: "下拉菜单来源与无效输入处理"
description: "选择手填选项或动态来源，启用多选并设定无效值处理方式。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Google 表格", "数据验证", "下拉菜单"]
sources:
  - title: "在单元格内创建下拉列表"
    url: "https://support.google.com/docs/answer/186103?hl=zh-Hans"
---

# 下拉菜单来源与无效输入处理

**Google 表格 → 选择输入单元格 → 数据 → 数据验证 → 添加规则**

- 核对规则应用范围，确保是需要显示菜单的单元格。“插入 → 下拉菜单”也可为选区创建规则。

- 在“条件 → 下拉菜单”中输入一个值，选定颜色。每增加一个选项就点“添加其他内容”。

- 集中维护选项时用“下拉菜单（来自某个范围）”，选择 `Lists!A2:A20` 等来源。排除标题并与输入区分开。

![下拉菜单 → 手填选项 · 来自某个范围 → Lists!A2:A20 · 允许多选 → 条状标签样式](./assets/diagram.svg)

- 彩色选项用“条状标签”样式。“允许多选”要求此样式，并应移除选项首尾空格。移动端无法选择多项。

- “高级选项”默认拒绝无效值。选“显示警告”可保留列表以外的输入并显示提示。

- 点“完成”。使用区域来源时，修改源单元格即可维护菜单。更换应用范围或移除规则时重新打开“数据验证”。
