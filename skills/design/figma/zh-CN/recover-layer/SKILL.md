---
name: figma-recover-layer
title: "版本历史、版本复制与局部恢复"
description: "命名版本节点、浏览自动保存记录，从历史副本取回指定图层且保留最新改动。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [版本历史, 复制版本, 恢复画框, 自动保存]
sources:
  - title: "View a file's version history"
    url: "https://help.figma.com/hc/en-us/articles/360038006754-View-a-file-s-version-history"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 版本历史、版本复制与局部恢复

在可编辑文件中操作。草稿和 Starter 文件通常只能查看最近 30 天的历史。

- 按 **Option+Cmd+S**（Windows **Ctrl+Alt+S**）为现稿保存版本，填写标题、说明，点 **Save**。

- 点空白画布，在文件名称菜单选 **Show version history**。展开自动保存组，选时间点预览当时的文件。也可用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Show version history** 打开版本历史。

- 在版本菜单选 **Duplicate** 创建可编辑副本，点提示中的 **Open** 单独打开。

![从历史副本只把缺失画框带回现稿](./assets/recover-layer.svg)

- 按 **Cmd+C**（Windows **Ctrl+C**）复制所需图层。回原文件退出历史视图，在目标页按 **Cmd+V**（Windows **Ctrl+V**）粘贴。

- **Restore this version** 将整个文件恢复至该时间点。恢复前的状态仍保存在版本历史中，已删除的评论不会随之恢复。
