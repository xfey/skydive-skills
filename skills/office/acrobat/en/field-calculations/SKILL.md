---
name: acrobat-field-calculations
title: "Calculation modes, validation and field order"
description: "Choose built-in arithmetic, simplified notation or a calculation script and resolve dependencies."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Calculate", "Simplified field notation", "Validate", "Format", "JavaScript"]
sources:
  - title: "Configure form fields for calculations"
    url: "https://helpx.adobe.com/acrobat/desktop/work-with-pdf-forms/customize-form-fields/set-calculation-fields.html"
  - title: "Field formatting options"
    url: "https://helpx.adobe.com/acrobat/desktop/work-with-pdf-forms/customize-form-fields/field-formatting.html"
  - title: "PDF forms preferences"
    url: "https://helpx.adobe.com/acrobat/desktop/work-with-pdf-forms/explore-basics/preferences.html"
---

# Calculation modes, validation and field order

Choose built-in arithmetic, simplified notation or a calculation script and resolve dependencies.

1. In `All tools > Prepare a form` open an input’s **Properties > Format > Number** for display precision. **Validate > Field value is in range** limits accepted input. Formatting to two decimals does not round the underlying calculation.

2. On the result field choose **Calculate > Value is the**, select sum or product and **Pick** the source fields. For mixed operators choose **Simplified field notation > Edit** and enter `Qty * Rate + Tax` without an equals sign.

![Qty × Rate → 3 × 20 · Subtotal → 60 · Subtotal + Tax → 60 + 6 → 66](./assets/field-calculations.svg)

3. For conditional logic choose **Custom calculation script > Edit**. `event.value = Math.max(0, Number(this.getField("Qty").value))` returns a nonnegative quantity for numeric input. Use exact field names and keep the output read-only.

4. In **Fields > Options > Set field calculation order** move subtotals above totals. If results fail to update, check **Preferences > Forms > Automatically calculate field values**. Avoid a result depending on itself.
