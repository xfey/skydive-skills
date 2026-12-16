---
name: powertoys-command-not-found
title: "管理 Command Not Found 命令建议"
description: "通过 PowerToys 设置将 PowerShell 7 反馈与 WinGet 包建议关联。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["找不到命令", "PowerShell 7", "WinGet"]
sources:
  - title: "找不到命令 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/cmd-not-found"
---

# 管理 Command Not Found 命令建议

通过 PowerToys 设置将 PowerShell 7 反馈与 WinGet 包建议关联。

1. 打开 **PowerToys 设置 > 找不到命令（Command Not Found）**。集成依赖 PowerShell 7 和 **Microsoft.WinGet.Client** 模块。

2. 选择**安装**。PowerToys 会启用 `PSFeedbackProvider` 和 `PSCommandNotFoundSuggestion` 两个实验功能。

3. 安装会将模块加载代码追加到 PowerShell 配置文件。文件不存在时会自动创建。

![设置 — 安装 → 新会话 — PowerShell 7 → 找不到命令 — WinGet 匹配项](./assets/diagram.svg)

4. 新开一个加载该配置文件的 PowerShell 7 会话。遇到无法识别的命令时可显示匹配的包建议，不会自动安装软件包。

5. 在同一设置页选择**卸载**可移除追加的配置代码。重新打开终端以加载修改后的配置。
