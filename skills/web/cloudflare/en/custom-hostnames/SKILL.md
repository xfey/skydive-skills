---
name: cloudflare-custom-hostnames
title: "Custom hostnames and SaaS fallback origin"
description: "Track hostname ownership and edge certificate issuance independently for customer domains."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Cloudflare for SaaS", "Custom Hostnames", "DCV"]
sources:
  - title: "Cloudflare Docs · Configuring Cloudflare for SaaS"
    url: "https://developers.cloudflare.com/cloudflare-for-platforms/cloudflare-for-saas/start/getting-started/"
---

# Custom hostnames and SaaS fallback origin

**Provider zone → SSL/TLS → Custom Hostnames**

Track hostname ownership and edge certificate issuance independently for customer domains.

- Enable **Cloudflare for SaaS**. In **DNS → Records** create a proxied hostname for the fallback service. Select it as **Fallback Origin** and wait for Active.

- A stable proxied CNAME such as `customers.example.com` can point at the fallback host. Publish that name as the customer-facing target.

- Choose **Add Custom Hostname**, enter the customer FQDN, select a certificate validation method and save. Default traffic uses the fallback unless overridden.

![Customer CNAME → SaaS target → Fallback origin / DCV record → CA validation → Active certificate](./assets/diagram.svg)

- Give the customer the exact ownership and DCV records shown. For prevalidation publish the requested TXT entries before routing the customer CNAME to the supplied target.

- Check **Hostname status** and **Certificate status** separately for Active. Verify the origin accepts the customer Host header. A bare apex may need flattening or apex proxying.
