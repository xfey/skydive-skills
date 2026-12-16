---
name: numbers-market-functions
title: "Stock quotes and historical exchange rates"
description: "Select quote attributes, retrieve a dated close and apply exchange rates in the correct direction."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Stock Quote", "STOCK", "STOCKH", "CURRENCY", "CURRENCYH"]
sources:
  - title: "Add stock information in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/add-stock-information-tan2e9e6d2d4/mac"
  - title: "STOCK function · Formulas and Functions Help · Apple Support"
    url: "https://support.apple.com/guide/functions/ffa729d49e1c/web"
  - title: "STOCKH function · Formulas and Functions Help · Apple Support"
    url: "https://support.apple.com/guide/functions/ffaedc3b1296/web"
  - title: "CURRENCY function · Formulas and Functions Help · Apple Support"
    url: "https://support.apple.com/guide/functions/ffa5d87a8c31/web"
  - title: "CURRENCYH function · Formulas and Functions Help · Apple Support"
    url: "https://support.apple.com/guide/functions/ffa3e86ad3f3/web"
---

# Stock quotes and historical exchange rates

Select quote attributes, retrieve a dated close and apply exchange rates in the correct direction.

1. Select a cell and choose **Insert > Stock Quote** in the toolbar. Search by company or symbol, choose **Attribute** and click outside the dialog to insert it.

2. Click **Edit as Formula** to inspect the arguments. `=STOCK("AAPL",0)` retrieves the previous market close over the internet. It does not track intraday ticks.

3. Use `=STOCKH(A2,0,B2)` with a symbol in A2 and a past trading date in B2. Attribute codes 0, 1, 2, 3 and 4 mean close, open, high, low and volume.

![Symbol → STOCK → Last close · Date → STOCKH → 0 · 1 · 2 · 3 · Currency → USD → CNY → Amount × rate](./assets/diagram.svg)

4. `=CURRENCY("USD","CNY")` returns units of the second currency per unit of the first at the previous market close. Multiply a USD amount by that rate for CNY. Reverse the codes to reverse direction.

5. Use `=CURRENCYH("USD","CNY",0,B2)` to request a dated closing rate. Keep B2 as a date and format the result with enough decimal places to preserve visible rate differences.
