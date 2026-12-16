---
name: tradingview-alerts-manager
title: "Alerts Manager, clones, presets and log"
description: "Pause rules, reuse conditions and separate current status from recorded triggers."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Alerts Manager", "Clone", "Alert presets", "Alerts Log"]
sources:
  - title: "TradingView · Manage alerts"
    url: "https://www.tradingview.com/support/solutions/43000595311/"
  - title: "TradingView · Alert presets"
    url: "https://www.tradingview.com/support/solutions/43000774194/"
  - title: "TradingView · How to set up alerts"
    url: "https://www.tradingview.com/support/solutions/43000595315/"
---

# Alerts Manager, clones, presets and log

**Right toolbar → Alerts → Alerts Manager**. Sort by ticker, name, creation or trigger time. Double-click a row to edit the definition.

- Use **Stop** to pause and **Resume** to restart. Read the status to distinguish a manual stop, an expired alert and an already triggered one-shot alert.

- Right-click → **Clone** where offered. Change the copy’s name, threshold and expiration before creating it. The original retains its settings.

![Alerts Manager — Stop · resume · Clone — Independent copy · Alerts Log — Events → CSV](./assets/controls.svg)

- An alert keeps indicator parameters from creation time. Recreate it from the updated chart to pick up new script inputs.

- For repeat use choose **Preset → Save alert preset…** in the creation dialog. Presets omit fixed value fields, drawing objects and webhook URLs. Supply those again.

- Open **Alerts Log → Options** to inspect and export triggers to CSV. The log records past events separately from the editable alert list.
