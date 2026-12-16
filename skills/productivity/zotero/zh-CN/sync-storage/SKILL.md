---
name: zotero-sync-storage
title: "数据同步、附件下载与存储范围"
description: "启用账号同步，选择文库，并控制附件随同步下载或按需获取。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["启用同步", "文件同步", "Zotero 云存储"]
sources:
  - title: "Zotero · Zotero Settings"
    url: "https://www.zotero.org/support/preferences"
  - title: "Zotero 8 · Default preferences"
    url: "https://github.com/zotero/zotero/blob/8.0/defaults/preferences/zotero.js"
  - title: "Zotero · Syncing"
    url: "https://www.zotero.org/support/sync"
  - title: "Zotero · Sync"
    url: "https://www.zotero.org/support/preferences/sync"
  - title: "Zotero 8 · zh-CN · preferences.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/preferences.dtd"
---

# 数据同步、附件下载与存储范围

macOS 打开 **Zotero > 设置…**（Windows/Linux 用**编辑 > 设置…**），进入**同步**，填写 Zotero 账号信息并点**启用同步**。

1. 点**选择文献库…**检查参与同步的文库。**自动同步**会双向收发更改。点环形箭头或按 `⇧⌘Y`（`Ctrl+Shift+Y`）可手动同步。

2. 数据同步包括元数据、分类、标签、笔记和 Zotero 注释。**同步全文内容**传输提取的检索文本，与文档文件本身分开。

![元数据和笔记 → 数据同步 · 存储附件 → 文件同步 · 链接原件 → 外部存储](./assets/sync-storage.svg)

3. 在**文件同步**下，个人文库可选择 Zotero 云存储或 WebDAV。群组附件另有 Zotero 云存储开关。本地链接文件不参与文件同步。

4. 将**下载文件**设为**在同步时**便于离线阅读，或设为**在需要时**节省空间。看到记录时文件可能仍只在远端。删除也会同步，需另留备份。
