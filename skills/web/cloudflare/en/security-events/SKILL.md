---
name: cloudflare-security-events
title: "Ray ID lookup and rule-match debugging"
description: "Trace a denial to the security service and rule that produced it."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Security Events", "Ray ID", "WAF"]
sources:
  - title: "Cloudflare Docs · Security Events"
    url: "https://developers.cloudflare.com/waf/analytics/security-events/"
  - title: "Cloudflare Docs · Rule phase interactions"
    url: "https://developers.cloudflare.com/waf/troubleshooting/phase-interactions/"
---

# Ray ID lookup and rule-match debugging

**Zone → Security → Analytics → Events**

Trace a denial to the security service and rule that produced it.

- Copy the Ray ID from the error page or `cf-ray` response header. Record the request time with time zone, exact host, method and path. Older navigation uses **Security → Events**.

- Set a narrow time range. Choose **Add filter → Ray ID → equals**, enter the ID without a trailing data-center suffix such as `-SIN`, then **Apply**.

- Expand **Sampled logs** and compare Action, Service, rule ID and matched request details. One request may generate multiple events. Look for a terminating Block or Challenge.

![cf-ray → Time + Ray ID → Event detail / Service + action → Rule ID → Scope + order](./assets/diagram.svg)

- Open the corresponding rule in **Security rules**. Check order, rewritten paths and whether a Skip targets that product. An earlier block prevents later checks.

- Sampling and retention can hide a request. Broaden filters incrementally and compare edge and origin status in traffic analytics. An origin 403 can have a Ray ID too.
