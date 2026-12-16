---
name: obsidian-sync-history
title: "同步历史、已删除文件与配置版本"
description: "区分最近同步活动与可恢复版本，找回已同步文件或配置。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["显示同步历史", "打开版本历史", "已删除文件", "配置文件的版本历史"]
sources:
  - title: "Obsidian 帮助 · 版本历史"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/Obsidian%20Sync/%E7%89%88%E6%9C%AC%E5%8E%86%E5%8F%B2.md"
  - title: "Obsidian 帮助 · 文件恢复"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E6%96%87%E4%BB%B6%E6%81%A2%E5%A4%8D.md"
  - title: "Obsidian 帮助 · 启动同步服务"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/Obsidian%20Sync/%E5%90%AF%E5%8A%A8%E5%90%8C%E6%AD%A5%E6%9C%8D%E5%8A%A1.md"
---

# 同步历史、已删除文件与配置版本

同步历史列出近期传输。单个文件的可恢复版本在独立历史窗口中查看。

1. 订阅 Obsidian 同步后，在`设置 > 核心插件`启用**同步**并连接远程仓库。按 `⌘P`（`Ctrl+P`）执行**显示同步历史**查看已同步的笔记和附件。

2. 右键单击文件，选**打开版本历史**。在左侧选择版本，右侧查看内容，点**恢复此版本**替换当前文件。

![各类历史记录的查看位置](./assets/sync-history.svg)

3. 删除或改名后可打开`设置 > 同步 > 已删除文件 > 查看`。选择文件及版本即可恢复到原路径。**批量恢复**支持勾选或 Shift 点击多选，但不能逐一预览。

4. 设置文件在`设置 > 同步 > 同步配置文件 > 配置文件的版本历史`。选择配置文件，恢复目标版本后重启 Obsidian。本机快照另在**文件恢复**中管理。
