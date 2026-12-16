---
name: cloudflare-security-events
title: "Ray ID 查询与规则命中排查"
description: "从拒绝响应定位实际执行操作的安全服务与规则。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["安全性事件", "Ray ID", "WAF"]
sources:
  - title: "Cloudflare Docs · Security Events"
    url: "https://developers.cloudflare.com/waf/analytics/security-events/"
  - title: "Cloudflare Docs · Rule phase interactions"
    url: "https://developers.cloudflare.com/waf/troubleshooting/phase-interactions/"
---

# Ray ID 查询与规则命中排查

**域 → 安全性 → 分析 → 事件**

从拒绝响应定位实际执行操作的安全服务与规则。

- 从错误页或 `cf-ray` 响应头复制 Ray ID。记录带时区的时间、主机、方法和路径。旧版入口是“安全性 → 事件”。

- 缩小时间范围。选择“添加筛选器 → Ray ID → 等于”，输入去掉 `-SIN` 等数据中心后缀的标识，点应用。

- 展开采样日志，比较操作、服务、规则 ID 和请求详情。同一请求可产生多个事件，查找终止处理的阻止或质询。

![响应头 cf-ray → 时间与 Ray ID → 事件详情 / 服务与操作 → 规则 ID → 范围与顺序](./assets/diagram.svg)

- 在安全规则打开对应规则，核对顺序、重写后的路径及跳过操作的目标产品。前面的阻止会让后续检查无法运行。

- 采样及保留期可能造成缺项。逐步放宽筛选，在流量分析中比对边缘及源站状态码。源站 403 也可能带 Ray ID。
