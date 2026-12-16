---
name: numbers-number-formats
title: "Numeric precision, percentages and accounting"
description: "Separate displayed decimal places from the value used in calculations."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Percentage", "Decimals", "Currency", "Accounting Style"]
sources:
  - title: "Format dates, currency, and more in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/format-dates-currency-and-more-tan23393f3a/15.4/mac/1.0"
  - title: "Create a custom cell format in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/create-a-custom-cell-format-tan090042718/15.4/mac/1.0"
---

# Numeric precision, percentages and accounting

Separate displayed decimal places from the value used in calculations.

1. Select cells and open `Format > Cell > Data Format`. Choose **Number** for numeric options or **Automatic** to let Numbers interpret new input.

2. Set **Decimals** or clear the field to return to Auto. Reducing visible digits rounds the display. A formula still uses the precise value, so a sum may differ from the sum of visible figures.

3. Choose **Percentage** for a stored fraction. Applying it to 0.125 yields 12.5%, while applying it to 12.5 yields 1,250%.

![Stored → 0.125 → Full precision · Percentage → 12.5% → 1 decimal · Formula → × 80 → 10](./assets/diagram.svg)

4. Use **Currency** to select the currency symbol and **Accounting Style** to show negative values in parentheses. Changing the symbol performs no exchange-rate calculation.

5. To round the value used downstream, enter `=ROUND(B2,2)` in another cell. Use a custom number format when the display needs fixed digits or literal units.
