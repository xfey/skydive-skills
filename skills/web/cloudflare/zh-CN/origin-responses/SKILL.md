---
name: cloudflare-origin-responses
title: "520 异常响应与 524 超时"
description: "区分无效 HTTP 响应与已连接但响应过慢的源站。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["错误 520", "错误 524", "Proxy Read Timeout"]
sources:
  - title: "Cloudflare Docs · Error 520"
    url: "https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-520/"
  - title: "Cloudflare Docs · Error 524"
    url: "https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-524/"
---

# 520 异常响应与 524 超时

**域 → 分析 → 流量 → 按响应状态筛选**

区分无效 HTTP 响应与已连接但响应过慢的源站。

- 按可用选项筛选单个主机和路径。对比失败与成功请求的方法和正文大小，记录 UTC 时间和 Ray ID。

- **520** 包括空响应、意外或格式错误的源站响应。检查应用崩溃、连接突断、缺失 HTTP 状态及含 Cookie 在内超过 128 KB 的标头。

- 若更换协议后出现 520，核对“速度 → 设置 → 协议优化 → HTTP/2 回源”与上游实际支持情况。查看源站错误日志中的协议异常。

![520 → 已连接 → HTTP 响应无效 / 524 → 已连接 → 读写超时](./assets/diagram.svg)

- **524** 表示连接成功后读写超时。当前默认代理读取超时为 125 秒。上传停滞可能触发独立的 30 秒写入超时。

- 对照源站处理耗时、数据库延迟和任务排队情况。长时间导出可异步生成并提供状态页。符合条件的企业域可调整读取超时。
