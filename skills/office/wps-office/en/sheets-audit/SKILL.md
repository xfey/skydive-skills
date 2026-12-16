---
name: wps-office-sheets-audit
title: "Formula arrows and stepwise evaluation"
description: "Follow a dependency in either direction and inspect a nested expression."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "Precedents", "Dependents", "Evaluate"]
sources:
  - title: "WPS Sheets Trace Precedents Feature User Guide"
    url: "https://help.wps.com/c/wps-sheets-formulas-functions/2104459972582166529-wps-sheets-trace-precedents-feature-user-guide"
  - title: "WPS Sheets Trace Dependents Feature Guide"
    url: "https://help.wps.com/c/wps-sheets-formulas-functions/2104459972305342465-wps-sheets-trace-dependents-feature-guide"
  - title: "WPS Sheets Formula Evaluation Feature User Guide"
    url: "https://help.wps.com/c/wps-sheets-formulas-functions/2104459971017691137-wps-sheets-formula-evaluation-feature-user-guide"
---

# Formula arrows and stepwise evaluation

Select a formula cell and choose `Formulas > Trace Precedents`. Arrows lead from inputs toward the selected result.

1. Select an input and choose **Trace Dependents** to find formulas affected by editing it. Repeat for the next dependency level where supported.

2. Use **Remove Arrows** to clear one direction or all traces. Removing arrows leaves formulas untouched.

![Precedents · Dependents · Evaluate](./assets/sheets-audit.svg)

3. Open `Formulas > Evaluate Formula`. The underline identifies the next expression. **Evaluate** substitutes its current result one step at a time.

4. Use **Step In** for an underlined reference containing another formula. **Step Out** returns to the caller, useful for finding the first error in a chain.
