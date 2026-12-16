---
name: tradingview-pine-editor
title: "Pine Editor versions, chart updates and logs"
description: "Manage script versions, update a chart instance and trace logged messages to bars."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Pine Editor", "Version history", "Pine Logs"]
sources:
  - title: "TradingView · How to work with Pine Editor"
    url: "https://www.tradingview.com/support/solutions/43000763320/"
  - title: "TradingView · I'd like to learn more about Pine logs"
    url: "https://www.tradingview.com/support/solutions/43000710876/"
  - title: "TradingView · Keyboard shortcuts"
    url: "https://www.tradingview.com/support/shortcuts/"
---

# Pine Editor versions, chart updates and logs

**Right toolbar → Pine → Pine Editor**. Drag the floating panel, dock it on the right, or choose **Move to bottom** for a horizontal editor.

- Click the script name → **Open script** for a saved file. **Make a copy** creates an independent editable file from accessible source.

- With editor focus, use **Save script / Save version** `⌘S` (`Ctrl+S`). Name the first save and use **Version history** to inspect earlier revisions.

![Pine Editor — Dock · detach · Version history — Save · copy · Pine Logs — Time → bar](./assets/controls.svg)

- **Add to chart** or **Update on chart** `⌘Enter` (`Ctrl+Enter`) applies the current script. Inspect editor diagnostics if the chart fails to update.

- Open **… → Pine Logs** for scripts that emit messages. Choose a script in the dropdown and filter by start date, severity or search text.

- Hover a row to jump to its source or chart bar. Historical timestamps use bar open time. Live messages use the time of the event.
