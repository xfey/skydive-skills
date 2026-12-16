---
name: gws-search-operators
title: "Gmail search operators and grouped alternatives"
description: "Combine addresses, quoted subjects, exclusions and multiple alternatives in one search."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Gmail", "Search operators", "OR", "Labels"]
sources:
  - title: "Refine searches in Gmail"
    url: "https://support.google.com/mail/answer/7190?hl=en"
---

# Gmail search operators and grouped alternatives

**Gmail → Search mail**

- `from:amy@example.com to:me` requires both conditions. Use `to:team@example.com` for a specific recipient.

- Add `subject:"weekly review"` to keep those words together in the subject. An unqualified phrase can also match the body.

- `from:amy OR from:lee` accepts either sender. Capitalize `OR` or enclose the alternatives in braces.

![from:amy to:me → Both terms · {from:amy from:lee} → Either sender · -label:done → Exclude done](./assets/diagram.svg)

- `{from:amy from:lee} label:review -label:done` requires the review label and excludes messages labeled done.

- A leading minus binds to the next term. Use `-subject:"out of office"` with no space after the minus.

- Gmail matches messages before showing conversations. Expand a thread if a different reply seems to violate an exclusion.
