---
name: cloudflare-pages-domains
title: "Pages 根域与外部子域接入"
description: "先在 Pages 关联主机名，再调整部署的 DNS 指向。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Pages", "自定义域", "CNAME"]
sources:
  - title: "Cloudflare Docs · Custom domains"
    url: "https://developers.cloudflare.com/pages/configuration/custom-domains/"
  - title: "Cloudflare Docs · Preview deployments"
    url: "https://developers.cloudflare.com/pages/configuration/preview-deployments/"
---

# Pages 根域与外部子域接入

**Workers 和 Pages → Pages 项目 → 自定义域 → 设置自定义域**

先在 Pages 关联主机名，再调整部署的 DNS 指向。

- 先检查生产 `pages.dev` 部署。填入完整自定义主机名并继续。根域与 `www` 需单独映射。

- 接入 `example.com` 等根域时，使用同帐户内已启用 Cloudflare 名称服务器的区域。激活前核对拟添加的记录。

- 外部 DNS 上的子域可在现有服务商添加 CNAME，如 `docs` 指向 `project.pages.dev`。处理同名地址冲突。

![根域 → 同帐户区域 → Pages / docs.example.com → 外部 CNAME → project.pages.dev](./assets/diagram.svg)

- 只建 CNAME 未关联 Pages 可能返回 522。若激活待处理，检查 CAA 授权以及拦截证书验证的重定向或 Access 策略。

- 等待生效并用 HTTPS 访问自定义主机。若重定向生产 pages.dev 地址，限定来源主机以保留预览 URL。
