---
name: miro-sharing
title: "白板角色、公开链接与复制权限"
description: "排查多种共享途径叠加的权限，区分编辑、复制、导出及版本恢复权限。"
app: miro
app_name: "Miro"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["定向邀请", "链接访问", "复制权限"]
sources:
  - title: "Sharing boards and inviting collaborators"
    url: "https://help.miro.com/hc/en-us/articles/360017730813-Sharing-boards-and-inviting-collaborators"
  - title: "How to allow or restrict copying and exporting boards and content"
    url: "https://help.miro.com/hc/en-us/articles/360018350399-How-to-allow-or-restrict-copying-and-exporting-boards-and-content"
  - title: "Board history: versions"
    url: "https://help.miro.com/hc/en-us/articles/360021668819-Board-history-versions"
---

# 白板角色、公开链接与复制权限

排查多种共享途径叠加的权限，区分编辑、复制、导出及版本恢复权限。

1. 点右上角 `Share → Invite`。输入邮箱，用空格分隔，选 `Can view`、`Can comment` 或 `Can edit`，再点 `Send invitations` 定向授权。

2. `Anyone with the link` 设置访客权限。`Anyone at` 加团队名控制团队范围。公开链接可能被转发到团队以外。

3. 在 `Share → Manage access` 更改个人角色或选 `Remove`。还要分别查看空间、团队、公司及链接共享，其他途径可能仍授予较高权限。

![定向邀请 · 链接访问 · 复制权限](./assets/diagram.svg)

4. 所有者和共同所有者可打开 `Share → Sharing settings → Permissions`，设置 `Who can copy board content` 后点 `Done`。该设置影响复制和导出。免费团队默认启用复制，无法更改。

5. 管理员限制可能让 `Anyone with board access` 选项消失。在支持版本恢复的方案中，团队编辑者还需要复制权限才能恢复旧版。
