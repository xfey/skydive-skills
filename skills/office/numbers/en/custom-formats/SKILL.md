---
name: numbers-custom-formats
title: "Custom number, date and text tokens"
description: "Compose reusable displays with token menus, literal text and conditional number rules."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Custom Format", "Tokens", "Leading Zeros", "Rules"]
sources:
  - title: "Create a custom cell format in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/create-a-custom-cell-format-tan090042718/15.4/mac/1.0"
  - title: "Format dates, currency, and more in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/format-dates-currency-and-more-tan23393f3a/15.4/mac/1.0"
---

# Custom number, date and text tokens

Compose reusable displays with token menus, literal text and conditional number rules.

1. Select cells and choose `Format > Cell > Data Format > Create Custom Format`. Name the format and select a **Type**. Drag tokens into the format field in display order.

2. For **Number**, open the integer token’s arrow to set digits and leading zeros. Five places can display 42 as 00042. Type literal units outside the token.

3. Add up to three numeric rules. For instance, give values below zero a separate pattern and zero a dash. Leave the base pattern for remaining values.

![Number → 42 → 00042 · Date → 2026-03-04 → 03 · 04 · Text → AB → ID–AB](./assets/diagram.svg)

4. For **Date & Time**, arrange day, month and year tokens and choose their forms from the arrows. For **Text**, leave the blue text token where the entered contents should appear.

5. Choose the saved format under **Data Format** and click **Edit Custom Format** to revise it. **Delete Format** returns cells using it to Automatic.
