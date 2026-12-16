---
name: cloudflare-r2-cors
title: "R2 CORS 策略与浏览器预检"
description: "匹配浏览器来源、方法和标头，保持对象权限独立。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["R2", "CORS", "预检"]
sources:
  - title: "Cloudflare Docs · Configure CORS"
    url: "https://developers.cloudflare.com/r2/buckets/cors/"
  - title: "Cloudflare Docs · Public buckets"
    url: "https://developers.cloudflare.com/r2/buckets/public-buckets/"
---

# R2 CORS 策略与浏览器预检

**R2 对象存储 → 存储桶 → 设置 → CORS 策略 → 添加 CORS 策略**

匹配浏览器来源、方法和标头，保持对象权限独立。

- 在 JSON 页填入规则数组。只读示例为 `[{"AllowedOrigins":["https://app.example.com"],"AllowedMethods":["GET","HEAD"]}]`。

- AllowedOrigins 填请求页面的协议、主机及可选端口。去掉路径及末尾斜杠。存储桶端点是目标。

- 预签名上传需包含 `PUT`，AllowedHeaders 列出实际请求字段，如 `Content-Type`。ExposeHeaders 可让脚本读取 `ETag`。

![OPTIONS → 来源与方法 → 预检结果 / 签名 PUT → R2 授权 → 暴露 ETag](./assets/diagram.svg)

- 保存后查看浏览器 OPTIONS 预检和实际响应。比对 Origin 和 Access-Control-Allow-Origin。MaxAgeSeconds 控制预检结果缓存。

- 策略变更后清除自定义域上的旧响应缓存。只有底层请求已获授权，CORS 才能让浏览器脚本读取响应。
