---
name: macos-finder-smb-sharing
title: "通过 SMB 文件共享发布文件夹"
description: "指定共享目录和各用户的权限，再从另一台 Mac 的访达连接。"
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["文件共享", "共享文件夹", "SMB"]
sources:
  - title: "设置文件共享 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mh17131/mac"
  - title: "设置 SMB 文件共享 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mh14107/mac"
---

# 通过 SMB 文件共享发布文件夹

指定共享目录和各用户的权限，再从另一台 Mac 的访达连接。

1. 在主机上打开`系统设置 > 通用 > 共享`，点按“文件共享”旁的信息按钮，打开“文件共享”。

2. 在“共享文件夹”下点按 **+**，选择目录并点按“打开”。点按 **−** 可停止共享列表中的文件夹，文件仍保留。

3. 先选中该文件夹，再点按“用户”下的 **+**。选择用户或群组，分配“只读”或“读与写”。另行检查“所有人”的权限。

![共享文件夹 → 选择目录 · 用户 → 分配账户权限 · 客户端访达 → ⌘K → smb://host/share](./assets/diagram.svg)

4. 打开“选项”，启用“使用 SMB 来共享文件和文件夹”。供 Windows 访问时，在“Windows 文件共享”下启用所需账户并确认密码。

5. 按住 Control 键点按共享文件夹列表中的目录，选取“高级选项”，可管理客人访问或要求此共享仅使用 SMB 加密连接。

6. 在另一台 Mac 的访达中选取`前往 > 连接服务器`（`⌘K`）。输入主机显示的 `smb://` 地址，用注册用户身份连接并选择共享。
