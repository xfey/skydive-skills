---
name: cloudflare-r2-buckets
title: "R2 存储桶对象与公开域名"
description: "上传对象，通过自定义域或开发 URL 控制公共访问。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["R2", "存储桶", "r2.dev"]
sources:
  - title: "Cloudflare Docs · Create new buckets"
    url: "https://developers.cloudflare.com/r2/buckets/create-buckets/"
  - title: "Cloudflare Docs · Upload objects"
    url: "https://developers.cloudflare.com/r2/objects/upload-objects/"
  - title: "Cloudflare Docs · Public buckets"
    url: "https://developers.cloudflare.com/r2/buckets/public-buckets/"
---

# R2 存储桶对象与公开域名

**帐户 → 存储和数据库 → R2 对象存储 → 概述**

上传对象，通过自定义域或开发 URL 控制公共访问。

- 选择创建存储桶，名称用 3–63 个小写字母、数字或连字符且首尾不能为连字符，创建前核对位置和存储类别。新桶默认私有。

- 打开桶并选择上传，选择文件后确认。检查对象键的前缀和大小写。同键上传可能替换已有内容。

- 生产使用“设置 → 自定义域 → 添加”。输入同帐户活动域中的主机名，核对 DNS 记录并连接域。

![自定义域 → WAF 与缓存 → R2 对象 / r2.dev → 公开开发入口 → 同一对象](./assets/diagram.svg)

- 生效后访问准确的对象路径，如 `/images/logo.svg`。桶根路径不会列出对象。WAF、Access 和缓存控制需使用自定义域。

- 选择“公共开发 URL → 启用”并输入 `allow`，可开启独立限速的 `r2.dev` 入口。若只允许通过受保护域名访问，选择禁用并输入 `disallow` 关闭此公开入口。
