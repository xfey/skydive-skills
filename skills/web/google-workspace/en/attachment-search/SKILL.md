---
name: gws-attachment-search
title: "Attachment, size and age searches"
description: "Find file types within a rolling date window and extend the search to Spam and Trash."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Gmail", "Attachments", "Size", "Date search"]
sources:
  - title: "Refine searches in Gmail"
    url: "https://support.google.com/mail/answer/7190?hl=en"
---

# Attachment, size and age searches

**Gmail → Search mail → Show search options**

- Check **Has attachment** or type `has:attachment` in the main search box. `filename:pdf` narrows by file type.

- `has:attachment {filename:pdf filename:xlsx}` accepts either extension. Use `filename:"report.pdf"` for a specific name.

- `larger:10M smaller:25M` tests the size of the entire email, including encoding and other attachments.

![newer_than:1y → Last year · older_than:30d → Skip recent mail · filename:pdf → PDF matches](./assets/diagram.svg)

- `older_than:30d newer_than:1y` keeps mail between 30 days and a year old. Units are `d`, `m` and `y` for days, months and years.

- For fixed boundaries use `after:2025/01/01 before:2025/02/01`. Relative boundaries move each time the query runs.

- Run `in:anywhere filename:pdf larger:10M older_than:1y` to include **Spam** and **Trash** alongside archived and inbox mail.
