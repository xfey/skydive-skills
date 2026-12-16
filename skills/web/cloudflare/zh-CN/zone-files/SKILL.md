---
name: cloudflare-zone-files
title: "BIND 区域文件导入与导出"
description: "批量编辑 DNS 时保留完整目标域名和 Cloudflare 代理属性。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["BIND", "区域文件", "DNS"]
sources:
  - title: "Cloudflare Docs · Import and export records"
    url: "https://developers.cloudflare.com/dns/manage-dns-records/how-to/import-and-export/"
---

# BIND 区域文件导入与导出

**域 → DNS → 记录 → 导入和导出**

批量编辑 DNS 时保留完整目标域名和 Cloudflare 代理属性。

- 点“导出”保存基线。BIND 文本记录 DNS 数据，规则、证书和帐户设置需另行保留。

- 在 `$ORIGIN example.com.` 下，`www 300 IN CNAME app.example.net.` 的名称是相对名称，目标是绝对域名。

- 外部 CNAME、MX、NS、SRV 目标末尾的点要保留。TXT 内容加引号。文件超过 256 KiB 时拆分，并在各部分保留适用的起始域。

![cf-proxied:false → 覆盖导入默认值 → 仅 DNS / 无标签 A 记录 → 勾选代理 → 已代理](./assets/diagram.svg)

- 在“导入 DNS 记录”选择文件。“代理导入的 DNS 记录”提供默认值，`cf_tags` 中明确的 `cf-proxied:false` 或 `true` 优先。

- 将导入的名称与现有记录比对，尤其注意别名冲突和重复 MX 优先级。委派前复查邮件和验证主机。
