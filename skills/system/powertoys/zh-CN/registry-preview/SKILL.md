---
name: powertoys-registry-preview
title: "用注册表预览检查和编辑 REG 文件"
description: "在树形视图中查看项和值，区分文件修改与写入系统注册表。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["注册表预览", "REG 文件", "注册表编辑器"]
sources:
  - title: "注册表预览 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/registry-preview"
---

# 用注册表预览检查和编辑 REG 文件

在树形视图中查看项和值，区分文件修改与写入系统注册表。

1. 启用 **PowerToys 设置 > 注册表预览**。在资源管理器右键 `.reg` 文件，选择**显示更多选项 > 预览**。文件上限为 10 MB。

2. 在树中选中注册表项即可在下方查看对应值。树形视图反映当前文件，随文本编辑实时更新。

3. 选**编辑**在记事本中打开文件。外部修改保存后，选择**重新加载**以重新读取文件。

![文件 — .reg ≤ 10 MB → 树形视图 — 项与值 → 打开项 — 注册表编辑器](./assets/diagram.svg)

4. 选**打开项（Open key）**，让注册表编辑器定位到高亮位置，可对比现有值与文件内容。

5. **写入注册表**会在 Windows 确认后导入预览数据。树中仅选中一个项并不会把导入范围限制到该项。
