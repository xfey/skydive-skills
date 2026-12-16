---
name: powertoys-explorer-monaco
title: "配置资源管理器中的 Monaco 源代码预览"
description: "展开紧凑的 JSON 和 XML，滚动长文件时保留当前作用域。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["文件资源管理器加载项", "Monaco", "JSON", "XML"]
sources:
  - title: "文件资源管理器加载项 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/file-explorer"
---

# 配置资源管理器中的 Monaco 源代码预览

展开紧凑的 JSON 和 XML，滚动长文件时保留当前作用域。

1. 进入 **PowerToys 设置 > 文件资源管理器加载项 > 预览窗格**，启用并展开**源代码文件（Monaco）**。

2. 在资源管理器按 **Alt+P** 并选择源文件。**自动换行**使长行适应窗格宽度，减少横向滚动。

3. **尝试为预览设置源代码格式**会为 JSON 和 XML 添加缩进。磁盘文件保持原样。

![源文件 — JSON · XML → 预览 — 换行与缩进 → 导航 — 粘滞滚动](./assets/diagram.svg)

4. 用 KB 设置**要预览的最大文件大小**。若小文件正常而同类型大文件不显示，可对照此阈值检查文件大小。

5. 启用粘滞滚动可保留所在函数或类的标题。**显示缩略图**（Minimap）占用横向空间，可配合以磅为单位的字号调整。
