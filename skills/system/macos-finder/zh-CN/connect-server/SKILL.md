---
name: macos-finder-connect-server
title: "连接 SMB 与 WebDAV 宗卷"
description: "按协议填写服务器地址，选择身份并挂载指定的网络共享。"
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["连接服务器", "SMB", "WebDAV", "AFP"]
sources:
  - title: "将 Mac 连接到共享的电脑和服务器 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mchlp1140/mac"
  - title: "可以连接的服务器和共享电脑 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mchlp3015/mac"
  - title: "连接到 WebDAV 服务器或断开连接 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mchlp1546/27/mac/27"
---

# 连接 SMB 与 WebDAV 宗卷

按协议填写服务器地址，选择身份并挂载指定的网络共享。

1. 选取`前往 > 连接服务器`（`⌘K`），找到“服务器地址”栏。也可用`前往 > 网络`（`⇧⌘K`）浏览可发现的电脑，再选“连接身份”。

2. 输入 `smb://host/share`，将主机和共享名替换成服务器的 DNS 名称或 IP 地址及共享名称。只填 `smb://host` 可在认证后选宗卷。

3. WebDAV 要用服务提供的完整网址，如 `https://host/dav/`。保留给定路径和协议，普通网页地址可能没有 WebDAV 服务。

![SMB → smb://host/share · WebDAV → https://host/dav/ · 旧版 AFP → afp://host/volume](./assets/diagram.svg)

4. `afp://host/volume` 是旧版 AFP 地址，仅适用于仍兼容的旧客户端和服务器。连接当前 Mac 文件共享时应取得 SMB 地址。

5. 点按“连接”。选“注册用户”并填写远端账户，或在允许时选“客人”。根据提示选择共享文件夹或宗卷。

6. 挂载后可在“位置”找到它。关闭文件并点按服务器旁的推出按钮以断开。网络设置更改后，应重新连接 WebDAV。
