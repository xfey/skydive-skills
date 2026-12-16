---
name: notion-site-customization
title: "网站页首、导航与自定义域名"
description: "网站自定义设置控制公开页首，域名映射负责连接已有主机名。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["页首", "导航", "自定义域名"]
sources:
  - title: "发布 Notion 站点"
    url: "https://www.notion.com/zh-cn/help/public-pages-and-web-publishing"
  - title: "编辑并自定义你的 Notion 网站"
    url: "https://www.notion.com/zh-cn/help/edit-and-customize-your-notion-sites"
  - title: "将自定义域名与 Notion 网站连接"
    url: "https://www.notion.com/zh-cn/help/connect-a-custom-domain-with-notion-sites"
---

# 网站页首、导航与自定义域名

网站自定义设置控制公开页首，域名映射负责连接已有主机名。

1. 付费方案在 `共享 → 发布` 打开网站自定义设置。选择 `主题`，用页面图标或上传图片设置 `网站图标`。

2. 在 `页首` 开关 `路径栏` 和 `搜索`。通过 `导航 → 添加页面` 选择链接、调整顺序并点击 `发布更改`。

3. 工作空间所有者可在 `设置 → 网站 → 域名 → 新域名 → 自定义域名` 添加单独计费的域名。每个域名需一个附加组件。

![页首 — 搜索与路径栏 · 导航 — 页面链接 · 自定义域名 — CNAME 与 TXT](./assets/diagram.svg)

4. 输入含子域的主机名。在 DNS 服务商处将 CNAME 指向 `external.notion.site.`，并复制 Notion 提供的 TXT 名称和专属值。

5. 等待 DNS 生效后返回点击 `验证`。在网站发布设置选择已连接的域名。页首导航与域名映射分别维护。
