---
name: gws-confidential-mode
title: "机密模式、验证码与提前撤销访问权限"
description: "设置邮件与附件的失效日期，并选择收件人的验证方式。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Gmail", "机密模式", "短信验证码"]
sources:
  - title: "发送和打开机密电子邮件"
    url: "https://support.google.com/mail/answer/7674059?hl=zh-Hans"
---

# 机密模式、验证码与提前撤销访问权限

**Gmail → 写邮件 → 切换机密模式（锁与时钟图标）**

- 从下拉菜单选择失效时间。正文和所有附件共用这一访问期限。

- 选“没有短信验证码”时，Gmail 收件人可直接打开，其他收件人通过电子邮件接收验证码。

- 选“短信验证码”时，按提示填写收件人的手机号码。支持情况取决于号码所属地区。

![Gmail 无短信验证 → 直接打开 · 其他邮箱无短信验证 → 邮件验证码 · 短信验证码 → 收件人手机](./assets/diagram.svg)

- 点“保存”。发送前可点草稿底部的“修改”更换失效日期或验证码方式。

- 如需提前终止访问，打开“已发邮件”中的机密邮件，点“移除访问权限”。附件也将无法打开。

- 收件界面会停用转发、复制、打印和下载功能。收件人仍能截屏或拍照。
