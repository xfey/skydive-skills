---
name: gws-importrange
title: "IMPORTRANGE 跨表连接与授权"
description: "链接指定范围，处理首次授权并减少跨文件刷新延迟。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Google 表格", "IMPORTRANGE", "允许访问"]
sources:
  - title: "IMPORTRANGE"
    url: "https://support.google.com/docs/answer/3093340?hl=zh-Hans"
---

# IMPORTRANGE 跨表连接与授权

**Google 表格 → 目标电子表格 → 空白单元格 → IMPORTRANGE**

- 把源电子表格网址粘到 A1。在 B2 输入 `=IMPORTRANGE(A1,"'Raw Data'!A1:D500")`。含空格的工作表名须加英文单引号。

- 等待 `#REF!` 出现，选中公式单元格，点“允许访问”。首次授权连接的是这两个电子表格文件。

- 若提示无权访问，先打开源网址申请权限。若提示数组无法展开，清空 B2:E501 内提示的阻挡单元格。

![源表 Raw Data → A1:D500 · 允许访问 → 连接两个文件 · 目标表 → B2:E501](./assets/diagram.svg)

- 授权后，目标文件的任何编辑者都能导入源文件的其他区域。若只想公开部分内容，应连接仅含该部分的独立文件。

- 可用命名范围替换地址，如 `=IMPORTRANGE(A1,"Totals")`。链接结果随源数据更新，要改值需在源文件操作。

- 刷新会等待源表完成计算，可能有延迟。先在源表汇总，每次请求控制在 10 MB 以内，避免循环引用或过长的链路。
