---
name: cloudflare-images
title: "Polish 与 URL 图片转换"
description: "选择自动优化或显式设置缩放、裁切和格式变体。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Polish", "Mirage", "图像转换"]
sources:
  - title: "Cloudflare Docs · Configure Polish"
    url: "https://developers.cloudflare.com/images/polish/configure-polish/"
  - title: "Cloudflare Docs · Transform via URL"
    url: "https://developers.cloudflare.com/images/optimization/transformations/url/"
  - title: "Cloudflare Docs · Cloudflare Mirage (deprecated)"
    url: "https://developers.cloudflare.com/speed/optimization/images/mirage/"
---

# Polish 与 URL 图片转换

**域 → 速度 → 设置 → 图像优化 → Polish**

选择自动优化或显式设置缩放、裁切和格式变体。

- 在支持的套餐中，无损模式移除多余元数据并保持像素质量。有损模式能进一步压缩 JPEG。可启用 AVIF、WebP 或两者，向兼容客户端提供较小变体。

- 修改 Polish 后清除一张样图的缓存，再次命中时查看 `Cf-Polished` 与 `Content-Type`。转换后更大时可能跳过。

- 指定尺寸时打开“帐户 → 图像 → 转换”，选择域并启用转换。在来源中限制允许的源站。

![/photo.jpg → Polish → 尺寸不变 / /cdn-cgi/image/ → width=640 → ≤ 640 px](./assets/diagram.svg)

- 在该域请求 `/cdn-cgi/image/width=640,fit=scale-down,format=auto/photo.jpg`。scale-down 避免放大，裁切变体需指定宽高和适合的 fit。

- 限制宽度种类可控制变体成本。Polish 不叠加到转换后的变体上。Mirage 已于 2025 年 9 月 15 日停用。
