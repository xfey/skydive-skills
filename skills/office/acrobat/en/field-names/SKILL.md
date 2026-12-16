---
name: acrobat-field-names
title: "Shared text fields, checkboxes and radio groups"
description: "Use field names and option values to define mirrored, independent or exclusive inputs."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Text field", "Checkbox", "Radio button", "Export Value"]
sources:
  - title: "Copy form fields"
    url: "https://helpx.adobe.com/acrobat/desktop/work-with-pdf-forms/create-forms/copy-fields.html"
  - title: "Field specific properties"
    url: "https://helpx.adobe.com/acrobat/desktop/work-with-pdf-forms/customize-form-fields/field-properties.html"
---

# Shared text fields, checkboxes and radio groups

Use field names and option values to define mirrored, independent or exclusive inputs.

1. In `All tools > Prepare a form` double-click a field and inspect **General > Name**. Copies made with `⌘C` and `⌘V` (Windows `Ctrl+C` and `Ctrl+V`) can share the name and value. Rename every independent text input.

2. In **Options** give text a **Default Value** for reset. **Multi-line** wraps text. **Scroll long text** can hide overflow in print. Use a character limit when the full value must fit.

![Name × 2 → Same text · Checkboxes → A + B · Radio group → A or B](./assets/field-names.svg)

3. Give independent **Checkbox** controls unique names. Set **Export Value** for the checked state and the default check separately. Same name and same export value can make copies toggle together.

4. Give mutually exclusive **Radio button** controls one group name and a different **Radio Button Choice** each. Enable **Buttons with the same name and choice are selected in unison** only for repeated representations of one option.
