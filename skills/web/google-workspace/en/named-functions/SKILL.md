---
name: gws-named-functions
title: "Named functions and importing definitions"
description: "Package a reusable expression with arguments and bring it into another spreadsheet."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Sheets", "Named functions", "Import"]
sources:
  - title: "Create & use named functions"
    url: "https://support.google.com/docs/answer/12504534?hl=en"
---

# Named functions and importing definitions

**Sheets → Data → Named functions → Add new function**

- For an existing formula, right-click the cell and choose **View more cell actions → Define named function** to start from its expression.

- Set **Function name** to `NET_AMOUNT`. Add the argument placeholders `amount` and `rate` in that order.

- Enter `=amount*(1-rate)` in **Formula definition**. Replace fixed cell references with parameters where the input should vary between calls.

![amount → 200 · rate → 10% · amount × (1 − rate) → 180](./assets/diagram.svg)

- Click **Next**. Add descriptions and examples, specify that rate is a fraction and click **Create**. `=NET_AMOUNT(200,10%)` returns 180.

- In a different spreadsheet choose **Data → Named functions → Import function**. Select the source file and functions, then click **Import**.

- An import overwrites a same-named definition. Include highlighted dependencies and import again if the source definition later changes.
