---
name: powertoys-backup-settings
title: "备份和还原 PowerToys 设置"
description: "选择备份目录，识别最新配置，并还原指定快照。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["常规设置", "备份和还原", "PTB"]
sources:
  - title: "常规设置 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/general"
  - title: "SettingsBackupAndRestoreUtils.cs · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/settings-ui/Settings.UI.Library/SettingsBackupAndRestoreUtils.cs"
---

# 备份和还原 PowerToys 设置

选择备份目录，识别最新配置，并还原指定快照。

1. 打开 **PowerToys 设置 > 常规 > 备份和还原**，在**位置**旁选**选择文件夹**，指定可写入的备份目录。

2. 选择**备份**。PowerToys 会写入 `settings_*.ptb` 存档。若设置与上次备份相同，可能跳过重复创建。

3. 选择**刷新**，在**备份信息**中查看来源、日期、文件名，以及当前设置与备份是否存在差异。

![位置 — 选择文件夹 → 备份 — settings_*.ptb → 还原 — 目录内最新备份](./assets/diagram.svg)

4. 还原使用所选位置中的最新备份。若要还原旧快照，将对应存档单独复制到另一文件夹，保留原文件名，再选择该位置。

5. 选择**还原**替换已保存设置。PowerToys 会按需重启。Hosts 文件备份在**主机文件编辑器**中另设位置。
