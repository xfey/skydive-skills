---
name: ga4-ecommerce-purchases
title: "Ecommerce purchases and item quantities"
description: "Separate item views, cart additions, units purchased and transactions."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Reports", "Monetization", "Ecommerce purchases"]
sources:
  - title: "Ecommerce purchases report"
    url: "https://support.google.com/analytics/answer/12924131?hl=en"
  - title: "Life cycle collection"
    url: "https://support.google.com/analytics/answer/12924233?hl=en"
---

# Ecommerce purchases and item quantities

**Reports → Monetization → Ecommerce purchases**

1. Select **Item name** or **Item ID** in the first column. Use IDs to separate variants sold under one name.

2. Compare **Items viewed**, **Items added to cart** and **Items purchased**. These are quantities. A purchase of two units can count twice under one item.

3. Use **+** for item brand or category. **Item revenue** derives from item price and quantity, excluding order-level shipping and tax.

![view_item → items array → Item viewed · add_to_cart → quantity = 2 → 2 units added · purchase → quantity = 2 → 1 transaction](./assets/ecommerce-purchases.svg)

4. For empty rows inspect `view_item`, `add_to_cart` and `purchase` in DebugView. Each needs populated `items` entries with consistent item identifiers.

5. For order counts open **Monetization → Transactions** and inspect `transaction_id`. Use **Purchase journey** for user drop-off through ordered stages.
