---
name: macos-finder-server-login
title: "服务器收藏、钥匙串与登录挂载"
description: "保存共享地址、记住登录信息，并在登录 Mac 时自动重新挂载宗卷。"
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["个人收藏服务器", "钥匙串", "登录时打开"]
sources:
  - title: "将 Mac 连接到共享的电脑和服务器 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mchlp1140/mac"
  - title: "登录时自动打开项目 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mh15189/26/mac/26"
---

# 服务器收藏、钥匙串与登录挂载

保存共享地址、记住登录信息，并在登录 Mac 时自动重新挂载宗卷。

1. 在`前往 > 连接服务器`（`⌘K`）输入 `smb://host/share`，点按 **+** 添加到个人收藏服务器。填入共享名可减少日后选择宗卷的步骤。

2. 选中已存地址后点按“连接”。地址栏旁的弹出式菜单也会列出最近连接。移除收藏只会移除该地址。

3. 以“注册用户”身份连接。若出现将密码记在钥匙串中的复选框，勾选后可在此 Mac 账户下重复使用登录信息。

![个人收藏服务器 → 记录地址 · 钥匙串 → 保存登录信息 · 登录时打开 → 尝试连接](./assets/diagram.svg)

4. 挂载共享后，前往`系统设置 > 通用 > 登录项与扩展 > 登录时打开`。点按 **+**，选择已挂载的服务器宗卷并点按“添加”。

5. 登录时系统会尝试连接。若网络或 VPN 稍后才可用，从 `⌘K` 重新连接。要沿用已存的登录信息，保持主机名写法一致。

6. 要停止自动挂载，选中登录项并点按 **−**。要断开本次连接，在访达推出宗卷。这两项操作相互独立。
