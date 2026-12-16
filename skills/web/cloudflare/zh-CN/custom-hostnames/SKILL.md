---
name: cloudflare-custom-hostnames
title: "自定义主机名与 SaaS 回退源"
description: "分别跟踪客户域名的所有权验证与边缘证书签发。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Cloudflare for SaaS", "自定义主机名", "DCV"]
sources:
  - title: "Cloudflare Docs · Configuring Cloudflare for SaaS"
    url: "https://developers.cloudflare.com/cloudflare-for-platforms/cloudflare-for-saas/start/getting-started/"
---

# 自定义主机名与 SaaS 回退源

**服务商域 → SSL/TLS → 自定义主机名**

分别跟踪客户域名的所有权验证与边缘证书签发。

- 启用 Cloudflare for SaaS。在“DNS → 记录”创建已代理服务主机，选为“回退源”并等待生效。

- 可用稳定的已代理 CNAME（如 `customers.example.com`）指向回退主机。将这个名称提供给客户作为目标。

- 选“添加自定义主机名”，输入客户完整域名，选择证书验证方式并保存。未指定替代源时，流量进入回退源。

![客户 CNAME → SaaS 目标 → 回退源 / DCV 记录 → CA 验证 → 证书生效](./assets/diagram.svg)

- 将界面显示的所有权及 DCV 记录原样提供给客户。预验证时先发布指定 TXT，再将客户 CNAME 指向给定目标。

- 分别确认主机名与证书状态均已生效。检查源站能否接受客户 Host 头。裸域可能需要扁平化或根域代理。
