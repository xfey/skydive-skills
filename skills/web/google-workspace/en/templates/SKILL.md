---
name: gws-templates
title: "Templates and filter-based replies"
description: "Save reusable draft text, replace a template and trigger it from an incoming mail filter."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Gmail", "Templates", "Canned Responses"]
sources:
  - title: "Create a template in Gmail"
    url: "https://support.google.com/mail/answer/14864208?hl=en"
  - title: "Create rules to filter your emails"
    url: "https://support.google.com/mail/answer/6579?hl=en"
---

# Templates and filter-based replies

**Gmail → Settings → See all settings → Advanced → Templates → Enable → Save Changes**

- In **Compose**, enter reusable text. Check for an automatically inserted signature so it won’t appear twice on reuse.

- Choose **More options → Templates → Save draft as template → Save as new template**. Name the entry. Older guides call these Canned Responses.

- In a draft or reply use **More options → Templates → Insert template** and select the name. Edit the inserted text independently.

![Save as new → New entry · Insert template → Editable draft · Send template → Filter match](./assets/diagram.svg)

- To update the saved text, insert it into a clean draft, edit, then use **Save draft as template → Overwrite Template** and select the old name.

- For automatic replies open **Show search options**, narrow **From** and **Subject**, then **Create filter → Send template**. Pick the template and create the filter.

- To stop replies, remove the rule under **Filters and Blocked Addresses**. **Delete template** permanently removes the saved text.
