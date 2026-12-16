---
name: powertoys-palette-extensions
title: "安装命令面板扩展并分配别名"
description: "用搜索别名或全局快捷键直接调用扩展命令。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["命令面板扩展", "扩展", "别名"]
sources:
  - title: "命令面板扩展 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/command-palette/finding-and-installing-extensions"
  - title: "命令面板设置 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/command-palette/settings"
---

# 安装命令面板扩展并分配别名

用搜索别名或全局快捷键直接调用扩展命令。

1. 按 **Win+Alt+Space** 打开命令面板，进入**设置 > 扩展 > 库（Gallery）**。可按作者、名称或类别筛选。

2. 打开详情选**安装**。库中会显示 WinGet 的安装、更新和卸载进度。

3. 在**扩展 > 已安装**中展开并启用扩展。若有专属设置页，可在其中调整搜索内容。

![扩展库 — WinGet 安装 → 别名 — 面板内调用 → 快捷键 — 全局调用](./assets/diagram.svg)

4. 选择命令，为它设置简短别名以便在面板内调用。分配全局热键后可直接从其他应用触发该命令。

5. 在面板设置中按 **Ctrl+E** 查找已分配的快捷键和别名。在**已安装**中禁用扩展即可暂停命令并保留安装。
