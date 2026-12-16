---
name: obsidian-plugin-management
title: "核心插件、第三方插件与受限模式"
description: "按仓库控制插件可用性，区分安装与启用，单独停用第三方扩展。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["核心插件", "第三方插件", "安全模式", "已安装插件"]
sources:
  - title: "Obsidian 帮助 · 插件"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E6%8F%92%E4%BB%B6.md"
  - title: "Obsidian 帮助 · 第三方插件"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%89%A9%E5%B1%95%20Obsidian/%E7%AC%AC%E4%B8%89%E6%96%B9%E6%8F%92%E4%BB%B6.md"
  - title: "Obsidian 帮助 · 插件安全"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%89%A9%E5%B1%95%20Obsidian/%E6%8F%92%E4%BB%B6%E5%AE%89%E5%85%A8.md"
  - title: "Obsidian 桌面版界面译文"
    url: "https://github.com/obsidianmd/obsidian-translations/blob/master/translations/zh.txt"
---

# 核心插件、第三方插件与受限模式

内置功能随 Obsidian 提供。各仓库分别记录启用的核心插件与第三方插件。

1. 打开`设置 > 核心插件`切换功能。按 `⌘P`（`Ctrl+P`）即可在适用场景找到命令。有独立选项的插件会增加设置页。

2. 在`设置 > 第三方插件`中，受限模式开关标为**安全模式**。开启后暂停第三方插件，核心命令仍可用。退出时可见**退出受限模式**与**允许社区插件**。

![受限模式下哪些插件会加载](./assets/plugin-management.svg)

3. 如需扩展，退出受限模式，点**浏览**，选中插件，依次点**安装**和**启用**。已安装的插件可以保持关闭。

4. 在**已安装插件**中切换单个插件，点**检查更新**检查版本，或用**卸载**移除。重新开启受限模式后仓库将不加载第三方插件。
