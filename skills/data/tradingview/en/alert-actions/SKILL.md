---
name: tradingview-alert-actions
title: "Alert notifications, placeholders and webhook JSON"
description: "Configure notification channels and send substituted alert fields as a JSON body."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Notifications", "Placeholders", "Webhook URL", "JSON"]
sources:
  - title: "TradingView · How to set up alerts"
    url: "https://www.tradingview.com/support/solutions/43000595315/"
  - title: "TradingView · How to use a variable value in alert"
    url: "https://www.tradingview.com/support/solutions/43000531021/"
  - title: "TradingView · How to configure webhook alerts"
    url: "https://www.tradingview.com/support/solutions/43000529348/"
---

# Alert notifications, placeholders and webhook JSON

**Create alert → Notifications**. Enable **Notify on app**, **Show pop-up**, **Send email** or **Play sound** independently.

- App pushes use the signed-in mobile app. Desktop pop-ups require notification permission. Email uses the account address.

- Under **Message** enter an alert name and message body. Placeholders resolve at trigger time. For JSON use `{"symbol":"{{ticker}}","close":"{{close}}","interval":"{{interval}}"}`.

![Notifications — App · pop-up · email · Message — {{ticker}} · {{close}} · Webhook URL — POST · JSON](./assets/controls.svg)

- These quotes make the three fields strings. Simple price alerts can report `1` for `{{interval}}` because they use minute data, even on a different chart interval.

- Enable two-factor authentication to use **Webhook URL**. Enter the receiving HTTPS endpoint. TradingView sends the message body by HTTP POST.

- Valid JSON uses `application/json`, other text uses `text/plain`. Only ports 80 and 443 are accepted. Requests exceeding three seconds are canceled.
