---
name: gws-plus-addresses
title: "加号别名与收件人过滤"
description: "用同一 Gmail 地址的不同后缀自动分类收件，无需另建账号。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Gmail", "加号地址", "别名"]
sources:
  - title: "通过其他地址或别名发送邮件"
    url: "https://support.google.com/mail/answer/22370?hl=zh-Hans"
  - title: "创建用于过滤电子邮件的规则"
    url: "https://support.google.com/mail/answer/6579?hl=zh-Hans"
---

# 加号别名与收件人过滤

**Gmail → 显示搜索选项 → 收件人**

- 原地址为 `user@gmail.com` 时，可使用 `user+tag@gmail.com`。`+` 与 `@` 之间的字词用于区分用途。

- 邮件仍送达原邮箱。别名没有独立的登录凭据、密码或存储配额。

- 搜索 `to:user+tag@gmail.com`。若经过邮寄名单转送，可对照 `deliveredto:user+tag@gmail.com` 与显示的“收件人”地址。

![user+tag@gmail.com → 收件人 · user@gmail.com → 原邮箱 · label:tag → 按标签查看](./assets/diagram.svg)

- 在“收件人”填完整别名，点“创建过滤器 → 应用标签”。为不同后缀各选一个标签即可分流。

- 只需在标签下浏览时加选“跳过收件箱”。标签名为 tag 时，用 `label:tag is:unread` 查找未读邮件。

- 部分表单会拒绝或移除加号。别人仍能看出原地址，收件人过滤器也不会更改回复时的“发件人”。
