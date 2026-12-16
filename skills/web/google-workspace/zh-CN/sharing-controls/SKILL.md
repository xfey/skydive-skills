---
name: gws-sharing-controls
title: "下载、打印、复制与转授限制"
description: "按角色限制文件操作，决定编辑者能否继续共享。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["云端硬盘", "下载", "复制", "打印"]
sources:
  - title: "共享和管理对 Google 云端硬盘中文件和文件夹的访问权限"
    url: "https://support.google.com/drive/answer/2494886?hl=zh-Hans"
  - title: "停止、限制或更改共享"
    url: "https://support.google.com/drive/answer/2494893?hl=zh-Hans"
---

# 下载、打印、复制与转授限制

**云端硬盘 → 选择文件 → 共享 → 设置（齿轮）**

- 以所有者身份打开文件共享设置。这里的操作限制与“常规访问权限”中的访问范围分开设置。

- 在允许下载、复制和打印的人员设置下，取消勾选“评论者和查看者”，移除这两种角色的相应操作。

- 若单独列出“编辑者”，可取消勾选以便将相应限制也应用于编辑者。以当前文件和账号显示的角色为准。

![常规访问权限 → 谁能打开 · 下载限制 → 谁能导出 · 编辑者共享 → 谁能授权](./assets/diagram.svg)

- 取消勾选“允许编辑者更改权限和共享内容”可阻止编辑者修改共享列表。它与隐藏下载操作分别生效。

- 返回“共享”并检查父文件夹权限。来自共享文件夹的继承权限仍可能带来更大访问范围。

- 这些开关限制云端硬盘中的操作，无法收回之前下载的副本，也不能防止读者拍摄屏幕。
