---
name: gws-drive-search
title: "云端硬盘搜索运算符与文件夹范围"
description: "组合所有者、类型、日期、接收者和星标条件，将结果限定到指定文件夹。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Google 云端硬盘", "搜索运算符", "位置"]
sources:
  - title: "在 Google 云端硬盘中搜索文件"
    url: "https://support.google.com/drive/answer/2375114?hl=zh-Hans"
---

# 云端硬盘搜索运算符与文件夹范围

**Google 云端硬盘 → 在云端硬盘中搜索 → 高级搜索**

- 在搜索框输入 `type:spreadsheet owner:me` 查找自己拥有的电子表格。多个运算符以空格连接。

- `to:lee@example.com` 查找共享给该账号的项目，`from:lee@example.com` 查找由对方共享的项目。所有权是另一项条件。

- `before:2025-01-01` 和 `after:2025-01-01` 按修改日期筛选，日期顺序为年、月、日。创建日期用 `createdbefore:` 或 `createdafter:` 加日期。

![type:spreadsheet → 文件类型 · owner:me is:starred → 所有者与星标 · before:2025-01-01 → 修改日期](./assets/diagram.svg)

- `is:starred type:spreadsheet owner:me` 保留自己拥有并加星标的表格。精确短语加双引号，排除字词可加 `-draft`。

- 限定文件夹时，在高级搜索选“位置”并浏览到目标文件夹。也可右键点击文件夹，在该文件夹中搜索，并核对位置标签。

- 已有查询 `parent:folderID` 中的 ID 取自文件夹网址中 `/folders/` 之后的部分。网页搜索可能将 `parent:` 当作文本。如果未出现位置标签，请在“位置”中选定文件夹。
