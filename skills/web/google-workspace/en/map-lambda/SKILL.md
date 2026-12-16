---
name: gws-map-lambda
title: "MAP and LAMBDA element-wise calculations"
description: "Bind one parameter per array to run a custom expression for each aligned position."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Sheets", "MAP", "LAMBDA"]
sources:
  - title: "MAP function"
    url: "https://support.google.com/docs/answer/12568985?hl=en"
  - title: "LAMBDA function"
    url: "https://support.google.com/docs/answer/12508718?hl=en"
---

# MAP and LAMBDA element-wise calculations

**Sheets → empty cell → MAP(array, LAMBDA(name, expression))**

- Test a standalone function with `=LAMBDA(n,n*2)(4)`. The trailing `(4)` supplies the input, producing 8.

- `=MAP(A2:A10,LAMBDA(n,n*2))` supplies each value automatically. Omit the trailing call inside MAP.

- `=MAP(A2:A10,B2:B10,LAMBDA(x,y,MAX(x,y)))` returns the larger value in each pair. A plain `MAX(A2:B10)` returns one maximum for the entire block.

![Row / x / y / MAX(x,y) · 2 / 4 / 8 / 8 · 3 / 6 / 2 / 6 · 4 / 3 / 3 / 3](./assets/diagram.svg)

- Keep input dimensions identical. The LAMBDA needs exactly one name per input array in order, followed by the expression.

- Names such as `qty` work. A cell address like `A1` is invalid. Use `IF(x="","",…)` inside the expression to suppress empty inputs.

- Each mapped position must return a single value. Combine multiple pieces with `TEXTJOIN` if a nested array would otherwise result.
