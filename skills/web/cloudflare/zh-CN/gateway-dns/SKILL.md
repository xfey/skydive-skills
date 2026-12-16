---
name: cloudflare-gateway-dns
title: "Gateway DNS 筛选与解析日志"
description: "对经过 Gateway 的 DNS 查询执行允许或阻止操作。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Gateway", "DNS 筛选", "Zero Trust"]
sources:
  - title: "Cloudflare Docs · DNS policies"
    url: "https://developers.cloudflare.com/cloudflare-one/traffic-controls/dns-policies/"
  - title: "Cloudflare Docs · Resolver endpoints"
    url: "https://developers.cloudflare.com/cloudflare-one/traffic-controls/resolver-endpoints/"
  - title: "Cloudflare Docs · DNS filtering"
    url: "https://developers.cloudflare.com/cloudflare-one/traffic-controls/get-started/dns/"
---

# Gateway DNS 筛选与解析日志

**Zero Trust → 流量控制 → 防火墙策略 → DNS → 添加策略**

对经过 Gateway 的 DNS 查询执行允许或阻止操作。

- 在“流量控制 → 解析器端点”配置 DNS 位置，将网络解析器指向分配的端点，或使用启用 Gateway DNS 的已注册客户端。

- 在流量区域选择选择器、运算符和值，如域名属于指定列表。Domain 覆盖子域，Host 匹配特定主机名。

- 受限域或类别选“阻止”。更具体的例外用“允许”，放在同一评估阶段范围重叠的宽泛阻止之前。

![DNS 查询 → 允许 → 解析地址 / DNS 查询 → 阻止 → Gateway DNS 日志](./assets/diagram.svg)

- 保存并发起新解析。在“Zero Trust → 洞察 → 日志 → DNS”查看查询、操作及策略。没有条目时检查流量日志设置。

- 本地缓存或浏览器使用其他安全 DNS 解析器会掩盖策略效果。DNS 策略无法区分同一主机下的 URL 路径。
