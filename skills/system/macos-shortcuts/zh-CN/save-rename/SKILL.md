---
name: macos-shortcuts-save-rename
title: "存储位置、覆盖与重新命名文件"
description: "区分为输出命名与修改磁盘上已有文件的名称。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["存储文件", "子路径", "如果文件已存在则覆盖", "重新命名文件"]
sources:
  - title: "共享操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdaf74d75a5/7.0/mac/26"
  - title: "使用列表操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd4dcacc115/7.0/mac/26"
  - title: "调整变量 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apda36b9018b/7.0/mac/26"
---

# 存储位置、覆盖与重新命名文件

区分为输出命名与修改磁盘上已有文件的名称。

1. 搜索**存储文件**并选择生成的内容。展开卡片，启用**询问存储位置**，每次运行时会显示存储对话框。

2. 关闭后可在编辑器中选择目标文件夹。在**子路径**中填写相对路径，例如 `Exports/report.txt`。

3. 存储前使用**设定名称**给无名称的结果提供文件名。扩展名应与实际编码格式一致。

![设定名称 — report.txt → 存储文件 — Exports/report.txt → 重新命名文件 — final.txt](./assets/diagram.svg)

4. 仅当目标应被替换时才启用**如果文件已存在则覆盖**。若要分别保留各版本，在名称中加入日期或**重复索引**。

5. 若要就地修改已有项目，添加**重新命名文件**并指定已存储的文件。后续文件操作使用重新命名后的结果。
