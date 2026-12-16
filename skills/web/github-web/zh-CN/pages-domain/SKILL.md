---
name: github-web-pages-domain
title: "自定义域、顶点域 DNS 与 HTTPS"
description: "验证域所有权，配置 DNS 记录并启用 HTTPS 重定向。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["存储库", "Pages", "Custom domain", "CNAME", "Enforce HTTPS"]
sources:
  - title: "GitHub Docs · 管理 GitHub Pages 网站的自定义域"
    url: "https://docs.github.com/zh/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site"
  - title: "GitHub Docs · 验证 GitHub Pages 的自定义域"
    url: "https://docs.github.com/zh/pages/configuring-a-custom-domain-for-your-github-pages-site/verifying-your-custom-domain-for-github-pages"
  - title: "GitHub Docs · 使用 HTTPS 保护 GitHub Pages 服务"
    url: "https://docs.github.com/zh/pages/getting-started-with-github-pages/securing-your-github-pages-site-with-https"
---

# 自定义域、顶点域 DNS 与 HTTPS

1. 在所有者帐户或组织进入 **Settings → Pages → Add a domain**。到 DNS 服务商添加所示 TXT 记录，点 **Verify** 后保留记录。

2. 在存储库 **Settings → Pages → Custom domain** 输入不含协议和路径的主机名，先点 **Save** 再调整 DNS 指向。

3. 分支发布会在源分支写入 `CNAME` 文件，自定义 Actions 部署直接使用设置。两者都不会代建 DNS 记录。

![TXT → 验证域所有权 · A / ALIAS / ANAME → 顶点域 · example.com · CNAME → 子域 · www.example.com](./assets/pages-domain.svg)

4. 为 `www` 添加指向 `OWNER.github.io` 的 CNAME，不带库路径。顶点域可在受支持时用 ALIAS 或 ANAME 指向该默认主机。

5. 也可为顶点域设置四条 A 记录，分别指向 `185.199.108.153`、`185.199.109.153`、`185.199.110.153` 和 `185.199.111.153`。避免使用通配记录。

6. DNS 检查完成并签发证书后勾选 **Enforce HTTPS**，该选项最长可能需 24 小时才可用。将资源网址改为 HTTPS 以避免混合内容。
