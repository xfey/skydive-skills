---
name: notion-webhook-actions
title: "Webhook actions, property selection and headers"
description: "Paid plans can send an HTTP POST from a button or database automation to a receiving URL."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Trigger", "Send webhook", "URL"]
sources:
  - title: "Webhook actions"
    url: "https://www.notion.com/help/webhook-actions"
  - title: "Database automations"
    url: "https://www.notion.com/help/database-automations"
---

# Webhook actions, property selection and headers

Paid plans can send an HTTP POST from a button or database automation to a receiving URL.

1. In a page button, database button or database automation choose `Add action → Send webhook`. Paste the receiving URL.

2. Choose `Add custom header` to add a `Key` and `Value` expected by the receiver. The request method is fixed to POST.

3. Database automations allow selecting the properties to send. Button properties cannot be selected for the payload. Page body blocks are excluded.

![Trigger — Click or event · Send webhook — POST + headers · URL — Page properties](./assets/diagram.svg)

4. An automation accepts up to five webhook actions. Notion has no payload preview, so inspect the request at the receiving endpoint.

5. Enterprise owners can control availability in `Settings → Connections → Allow webhooks in automations`.
