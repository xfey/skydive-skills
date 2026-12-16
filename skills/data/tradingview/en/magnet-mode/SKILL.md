---
name: tradingview-magnet-mode
title: "Magnet Mode and OHLC snapping"
description: "Control snapping while placing an anchor or editing an existing point."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Magnet Mode", "Weak magnet", "Strong magnet", "OHLC"]
sources:
  - title: "TradingView · Magnet Mode"
    url: "https://www.tradingview.com/support/solutions/43000722509/"
  - title: "TradingView · Drawing points don't snap to OHLC values correctly"
    url: "https://www.tradingview.com/support/solutions/43000472715/"
  - title: "TradingView · Drawing tools available on TradingView"
    url: "https://www.tradingview.com/support/solutions/43000703396/"
---

# Magnet Mode and OHLC snapping

**Left toolbar → Magnets ▾** (Magnet Mode). Select **Weak Magnet** or **Strong Magnet**, then activate a drawing with price anchors.

- Weak Magnet snaps when the pointer is close to an open, high, low or close. Move farther away to place a point freely. **Snap to indicators** also includes indicator plots.

- Strong Magnet forces the anchor onto the nearest available OHLC value of the bar under the cursor.

![Weak magnet — Near a price · Strong magnet — Nearest OHLC · Temporary toggle — ⌘ / Ctrl](./assets/controls.svg)

- Hold `⌘` (`Ctrl`) while drawing to invert the current mode temporarily. With Magnet already on, holding the key frees the point.

- To resnap an existing endpoint, select the drawing and move the point with the modifier held. Release the key to restore the prior setting.

- Zoom in to separate adjacent bars or type the exact bar and price under **Settings → Coordinates**. Dragging the object body with the modifier clones it.
