---
name: powertoys-rename-scope
title: "限定 PowerRename 批处理范围并撤销"
description: "在应用前将替换范围限定到选中行、文件主名或扩展名。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["PowerRename", "预览", "扩展名"]
sources:
  - title: "PowerRename · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/powerrename"
---

# 限定 PowerRename 批处理范围并撤销

在应用前将替换范围限定到选中行、文件主名或扩展名。

1. 在文件资源管理器中选中项目，右键选择**使用 PowerRename 重命名**。分别设置**包括文件**、**包括文件夹**和**包括子文件夹**。

2. 选择**应用对象 > 仅文件名**保留后缀，**仅扩展名**只改后缀。修改扩展名不会转换文件内容。

3. 输入**搜索**和**替换为**。启用**区分大小写**可限定字母大小写。**匹配所有出现的项**会替换每个名称内的全部匹配。

![原始名称 — txt.txt → 仅文件名 — new.txt → 仅扩展名 — txt.new](./assets/diagram.svg)

4. 对照原始列与重命名列。取消勾选单行可跳过已匹配的项目。先处理同名结果，再选**应用**。

5. 批处理后立即回到原资源管理器窗口，按 **Ctrl+Z** 执行**撤消重命名**。之后的文件操作可能占用这次撤销机会。
