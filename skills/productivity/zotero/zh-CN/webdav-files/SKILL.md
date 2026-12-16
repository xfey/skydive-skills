---
name: zotero-webdav-files
title: "WebDAV 验证与个人附件同步"
description: "配置 WebDAV 地址，避免重复目录，同时保留群组的 Zotero 云存储。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["WebDAV", "验证服务器", "文件同步"]
sources:
  - title: "Zotero · Sync"
    url: "https://www.zotero.org/support/preferences/sync"
  - title: "Zotero · Syncing"
    url: "https://www.zotero.org/support/sync"
  - title: "Zotero 8 · zh-CN · preferences.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/preferences.dtd"
---

# WebDAV 验证与个人附件同步

在**设置 > 同步 > 文件同步**中启用**我的文库**附件同步，选择 **WebDAV**。文献记录仍需启用 Zotero 账号同步。

1. 选择服务商要求的协议，通常为 HTTPS。在**网址**填写 WebDAV 主机和路径。协议已单独选择时无需再写进文本框。

2. Zotero 会在所填位置后添加 `/zotero`。若目标为 `dav.example.org/files/zotero`，根路径只需填 `dav.example.org/files`。

![Zotero 账号 → 记录和笔记 · WebDAV /zotero → 个人附件 · Zotero 云存储 → 群组附件](./assets/webdav-files.svg)

3. 输入 WebDAV 用户名和服务商密码或应用密码，点**验证服务器**。若提示创建 Zotero 目录，确认后运行同步。

4. 每台电脑分别配置相同服务。验证成功表示连接可用。群组文库仍需 Zotero 云存储和群组文件权限。
