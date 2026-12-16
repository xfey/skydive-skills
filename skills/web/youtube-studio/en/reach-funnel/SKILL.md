---
name: yt-studio-reach-funnel
title: "Impressions, CTR and watch time funnel"
description: "Trace registered thumbnail exposure through views and average view duration."
app: youtube-studio
app_name: "YouTube Studio"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Impressions", "CTR", "Average view duration", "Watch time"]
sources:
  - title: "YouTube Help · Reach reports"
    url: "https://support.google.com/youtube/answer/9314355?hl=en"
  - title: "YouTube Help · Impressions and watch time"
    url: "https://support.google.com/youtube/answer/9314486?hl=en"
---

# Impressions, CTR and watch time funnel

**Analytics → Content → Videos → Impressions and how they led to watch time**

- For one upload open **Content → video → Analytics → Reach**. Match dates and format before comparing with the channel funnel.

- A registered impression generally requires at least half the thumbnail visible for more than one second on an eligible YouTube surface.

- **Impressions click-through rate** divides views from counted impressions by those impressions. At 10,000 impressions and 5% CTR expect about 500 attributed views.

![10,000 → Impressions · 5% CTR → 500 views · 4 min each → ≈ 33.3 hours](./assets/diagram.svg)

- Multiply those views by their **Average view duration**. At four minutes each, 2,000 minutes gives roughly 33.3 hours of watch time from impressions.

- External embeds, notifications and end screens can produce views outside this denominator. Total views divided by impressions gives a misleading CTR.

- Break down by traffic source if CTR falls as impressions grow. Wider recommendation exposure can change the audience mix while total watch time rises.
