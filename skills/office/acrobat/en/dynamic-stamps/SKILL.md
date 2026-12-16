---
name: acrobat-dynamic-stamps
title: "Custom stamps and calculated date stamps"
description: "Add a calculated text field to the generated stamp PDF so each placement records its own date."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Custom stamps", "Dynamic", "JavaScript", "Calculate"]
sources:
  - title: "Add or modify stamps"
    url: "https://helpx.adobe.com/acrobat/desktop/share-and-review-documents/use-stamps/add-modify-stamps.html"
  - title: "Create custom stamps"
    url: "https://helpx.adobe.com/acrobat/desktop/share-and-review-documents/use-stamps/create-custom-stamps.html"
  - title: "Create custom dynamic stamps"
    url: "https://helpx.adobe.com/acrobat/desktop/share-and-review-documents/use-stamps/automate-date-time.html"
---

# Custom stamps and calculated date stamps

Add a calculated text field to the generated stamp PDF so each placement records its own date.

1. Choose `All tools > Add a stamp > Custom stamps > Create`. Browse to the artwork, confirm the preview, set **Category** to **Dynamic** and name it. A static stamp needs no further editing.

2. Open the generated stamp PDF in `~/Library/Application Support/Adobe/Acrobat/DC/Stamps` (Windows `%APPDATA%\Adobe\Acrobat\DC\Stamps`). Identify it by its artwork. Editing the original source image will not update this copy.

![Artwork → Stamp PDF · Calculate → Current date · Placement → 2026-01-15](./assets/dynamic-stamps.svg)

3. Use `All tools > Prepare a form > Create form` and add a **Text field** over the date area. Double-click it and choose **Calculate > Custom calculation script > Edit**. Enter `event.value = util.printd("yyyy-mm-dd", new Date())`.

4. Save the stamp PDF in place. Return to the target, select the custom stamp and click to place it. The placed annotation captures the value at stamping time. Existing marks do not tick forward.
