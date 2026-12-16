---
name: ga4-cross-domain
title: "跨网域衡量与链接参数检查"
description: "让多个已部署代码的网域沿用访客和会话标识，定位链接参数丢失的位置。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["数据收集", "配置代码设置", "配置您的网域", "_gl"]
sources:
  - title: "设置跨网域衡量"
    url: "https://support.google.com/analytics/answer/10071811?hl=zh-Hans"
---

# 跨网域衡量与链接参数检查

**管理 → 数据收集和修改 → 数据流 → 网站 → 选择数据流 → 配置代码设置 → 配置您的网域**

1. 参与衡量的所有网页都使用同一网站数据流和 `G-` ID。纳入能部署代码的各个网域，包括出发网域。

2. 用**添加**接受适用的建议，或点**添加条件**，选匹配类型并输入网域。各条件按“或”匹配。

3. **保存**后从一个网域实际点击链接或提交表单到另一个网域。直接粘贴目标网址会跳过附加参数的过程。

![来源网域 → shop.example → G-1234567890 · 链接附加参数 → ?_gl=… → 重定向时保留 · 目标网域 → pay.example → G-1234567890](./assets/cross-domain.svg)

4. 查看目标网址中的 `_gl`。若参数消失，在浏览器网络面板中保留日志，逐次检查重定向，确保每一跳都转发查询字符串。

5. 配置后，指向这些网域的链接不会再触发增强型衡量的出站点击。单独排除引荐来源无法跨网域传递客户端 ID。
