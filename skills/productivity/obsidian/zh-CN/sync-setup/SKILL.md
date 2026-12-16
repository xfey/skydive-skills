---
name: obsidian-sync-setup
title: "Obsidian 同步连接与选择性同步"
description: "将多个本地仓库连接到同一远程仓库，按设备选择同步的附件、文件夹与设置。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["同步", "远程仓库", "选择性同步", "同步配置文件"]
sources:
  - title: "Obsidian 帮助 · 启动同步服务"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/Obsidian%20Sync/%E5%90%AF%E5%8A%A8%E5%90%8C%E6%AD%A5%E6%9C%8D%E5%8A%A1.md"
  - title: "Obsidian 帮助 · 本地仓库与远程仓库"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/Obsidian%20Sync/%E6%9C%AC%E5%9C%B0%E4%BB%93%E5%BA%93%E4%B8%8E%E8%BF%9C%E7%A8%8B%E4%BB%93%E5%BA%93.md"
  - title: "Obsidian 帮助 · 同步文件和设置"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/Obsidian%20Sync/%E5%90%8C%E6%AD%A5%E6%96%87%E4%BB%B6%E5%92%8C%E8%AE%BE%E7%BD%AE.md"
---

# Obsidian 同步连接与选择性同步

Obsidian 同步需要订阅。每台设备使用自己的本地文件夹，并连接到同一远程仓库。

1. 在`设置 > 关于`登录账号，启用`设置 > 核心插件 > 同步`。打开`设置 > 同步 > 远程仓库 > 选择`。

2. 首台设备选**新建远程仓库**。设定**远程仓库名称**、**区域**和加密方式。端到端加密使用的**自定义加密密码**与账号登录密码分开。

![一个远程仓库与两份设备本地副本](./assets/sync-setup.svg)

3. 选**同步**，按提示**解锁**。在**开始同步**前通过**选择性同步**设置文件类型及**需要排除的文件夹**。在**同步配置文件**下选择**快捷键**、**主题与 CSS 样式代码片段**等项目。

4. 另一设备在仓库管理器选**同步远程仓库**，连接已有远程仓库。逐台设置排除项。更改配置同步后重启 Obsidian，在**同步日志**查看传输情况。
