---
name: gws-sheet-chips
title: "People, file and date chips in cells"
description: "Insert rich references with @, open previews and distinguish dates from dropdown choices."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Sheets", "Smart chips", "Date", "People"]
sources:
  - title: "Insert smart chips in your Google Sheets"
    url: "https://support.google.com/docs/answer/12319513?hl=en"
  - title: "Create an in-cell dropdown list"
    url: "https://support.google.com/docs/answer/186103?hl=en"
---

# People, file and date chips in cells

**Sheets → cell → type @ → select a suggestion**

- Type a name or email after `@` for a **People** chip. Hover for contact details. Mentioning a person does not share the spreadsheet.

- Type part of a Drive filename after `@`. Select the matching **File** chip and hover to preview. Opening the file still requires access.

- For a meeting, type the Calendar event title and choose the event suggestion. Its preview points to the event rather than just a day.

![@ + email → Contact card · @ + filename → File preview · @date → Date picker](./assets/diagram.svg)

- Use `@date` for the date picker or `@today` for today’s date. Use `=TODAY()` if the displayed day should recalculate.

- For status choices choose **Insert → Dropdown** or `@` → **Dropdown**. Edit the options under **Data → Data validation**.

- A cell can mix text and chips. Keep one chip per cell for formulas, since references to cells with multiple chips have calculation limits.
