---
name: tradingview-chart-csv
title: "Export chart data and indicator values to CSV"
description: "Control loaded history and select the chart to download in a grid."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Download chart data", "Export chart data", "CSV", "OHLC"]
sources:
  - title: "TradingView · How to export chart data"
    url: "https://www.tradingview.com/support/solutions/43000537255/"
  - title: "TradingView · How to view chart data as a table"
    url: "https://www.tradingview.com/support/solutions/43000765410/"
  - title: "TradingView · TradingView layouts: a quick guide"
    url: "https://www.tradingview.com/support/solutions/43000746975/"
---

# Export chart data and indicator values to CSV

**Top toolbar → Manage layouts ▾ → Download chart data…** (also labeled **Export chart data…**). Select the source chart from the dialog.

- Before downloading, set the symbol, session, chart type and interval. Synthetic candles and adjusted prices can change the values exported.

- Load additional history by scrolling toward earlier dates or dragging the time axis. The file is limited to loaded chart data and available bar history.

![Loaded bars — Pan left · Chart data — OHLC + plots · Download — CSV](./assets/controls.svg)

- Add the indicators whose numerical plots you need. Right-click the chart → **Table view** to inspect timestamps and values for visible plots.

- Select a time format if offered. **UNIX** uses epoch timestamps. **ISO** includes human-readable date and time. Preserve the time field when importing into a spreadsheet.

- Click **Download**. Check the first and last timestamps and column headings. Drawings and chart styling stay in the layout and have no equivalent price columns.
