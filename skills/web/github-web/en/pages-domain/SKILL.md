---
name: github-web-pages-domain
title: "Custom domains, apex DNS and HTTPS"
description: "Verify ownership, map DNS records and enable certificate-backed redirects."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Pages", "Custom domain", "CNAME", "Enforce HTTPS"]
sources:
  - title: "GitHub Docs · Managing a custom domain for your GitHub Pages site"
    url: "https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site"
  - title: "GitHub Docs · Verifying your custom domain for GitHub Pages"
    url: "https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/verifying-your-custom-domain-for-github-pages"
  - title: "GitHub Docs · Securing your GitHub Pages site with HTTPS"
    url: "https://docs.github.com/en/pages/getting-started-with-github-pages/securing-your-github-pages-site-with-https"
---

# Custom domains, apex DNS and HTTPS

1. For the owning account or organization go to **Settings → Pages → Add a domain**. Add the displayed TXT record at the DNS provider, then click **Verify** and retain the record.

2. In repository **Settings → Pages → Custom domain** enter the hostname without a scheme or path and click **Save** before directing DNS traffic.

3. Branch publishing writes a `CNAME` file to the source branch. A custom Actions deployment uses the setting directly. Neither creates a DNS record.

![TXT → Domain verification · A / ALIAS / ANAME → Apex · example.com · CNAME → Host · www.example.com](./assets/pages-domain.svg)

4. For `www` add a CNAME to `OWNER.github.io` without the repository path. For the apex use ALIAS or ANAME pointing to that default host if supported.

5. Alternatively set four apex A records to `185.199.108.153`, `185.199.109.153`, `185.199.110.153` and `185.199.111.153`. Avoid wildcard records.

6. After the DNS check and certificate issuance, enable **Enforce HTTPS**. It can take 24 hours to appear. Replace insecure asset URLs to avoid mixed content.
