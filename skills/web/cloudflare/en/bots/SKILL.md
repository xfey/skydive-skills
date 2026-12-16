---
name: cloudflare-bots
title: "Bot Fight Mode and Super Bot Fight Mode"
description: "Choose zone-wide bot checks or category actions with targeted exceptions."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Bot Fight Mode", "Super Bot Fight Mode", "Verified bots"]
sources:
  - title: "Cloudflare Docs · Bot Fight Mode"
    url: "https://developers.cloudflare.com/bots/get-started/bot-fight-mode/"
  - title: "Cloudflare Docs · Super Bot Fight Mode"
    url: "https://developers.cloudflare.com/bots/get-started/super-bot-fight-mode/"
---

# Bot Fight Mode and Super Bot Fight Mode

**Zone → Security → Settings → Bot traffic**

Choose zone-wide bot checks or category actions with targeted exceptions.

- **Bot Fight Mode** issues computational challenges to detected automation across the zone. WAF custom rule **Skip** cannot exempt a route from this mode.

- Turn the basic mode off before enabling **Super Bot Fight Mode** on a supported plan. Use the edit icons for available traffic categories.

- Review **Definitely automated**, **Likely automated** where available, and **Verified bots** separately. Blocking verified crawlers may affect search indexing.

![Basic mode → Zone-wide check → No WAF Skip / Super mode → Category action → Scoped Skip available](./assets/diagram.svg)

- Check **Static resource protection** before extending checks to images and scripts. Inspect **Security → Analytics → Events** for the actual mitigating service.

- For a verified integration affected by Super mode create an earlier custom **Skip** rule limited to its host, path and trusted source. Select only **Super Bot Fight Mode** as the component.
