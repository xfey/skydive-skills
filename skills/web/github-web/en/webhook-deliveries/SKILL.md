---
name: github-web-webhook-deliveries
title: "Webhook payloads and delivery retries"
description: "Inspect the request and response for a specific delivery and replay an event safely."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Webhooks", "Recent deliveries", "Payload", "Redeliver"]
sources:
  - title: "GitHub Docs · Creating webhooks"
    url: "https://docs.github.com/en/webhooks/using-webhooks/creating-webhooks"
  - title: "GitHub Docs · Viewing webhook deliveries"
    url: "https://docs.github.com/en/webhooks/testing-and-troubleshooting-webhooks/viewing-webhook-deliveries"
  - title: "GitHub Docs · Redelivering webhooks"
    url: "https://docs.github.com/en/webhooks/testing-and-troubleshooting-webhooks/redelivering-webhooks"
---

# Webhook payloads and delivery retries

1. With admin access open repository **Settings → Webhooks**. Select the webhook URL and open **Recent deliveries** for the last three days.

2. For a new integration use **Add webhook**, specify **Payload URL**, **Content type** and a shared **Secret**, select events and confirm **Add webhook**.

3. Open a delivery GUID. In **Request** compare `X-GitHub-Event` and `X-GitHub-Delivery` with the event type and identifier in the receiving service.

![Request → Event and payload · Response → HTTP status and body · Redeliver → Repeat original event](./assets/webhook-deliveries.svg)

4. Inspect **Payload** for the action and repository. **Response** shows the HTTP status, headers and body returned by the endpoint.

5. A timeout can occur after the receiver processes an event. Check whether the delivery was already applied before repeating a state-changing action.

6. After correcting the receiver select **Redeliver** on the original entry. Inspect the new result. Redelivery repeats the original payload with the same delivery ID.
