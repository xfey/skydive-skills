---
name: powertoys-palette-links
title: "为命令面板书签传参并复制命令链接"
description: "命名目标、在搜索框中提供参数，并管理命令链接的长期权限。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["命令面板", "书签", "命令链接"]
sources:
  - title: "命令面板 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/command-palette/overview"
  - title: "命令面板设置 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/command-palette/settings"
---

# 为命令面板书签传参并复制命令链接

命名目标、在搜索框中提供参数，并管理命令链接的长期权限。

1. 按 **Win+Alt+Space** 打开**书签**，为文件、文件夹、网址或 Shell 命令创建命名条目。

2. 在网址的搜索参数中插入 `{query}` 这样的占位符。按名称运行书签，直接在面板提示处填写内容。

3. 要从别处调用现有顶层命令，可右键选择**复制命令链接**。链接使用 `x-cmdpal` 协议。

![书签 — {query} → 命令链接 — x-cmdpal → 权限 — 运行一次](./assets/diagram.svg)

4. 只处理本次请求时选**运行一次**。选择**始终允许**后，无论哪个应用打开该命令链接，授权都有效。

5. 在**设置 > 常规 > 始终允许的命令链接**中可逐条撤销。关闭**启用外部命令链接**可阻止外部命令。
