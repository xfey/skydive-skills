---
name: notion-database-templates
title: "Database defaults and repeating templates"
description: "Defaults choose the content of a new page. Repetition creates pages on a schedule."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Database templates", "Repeat", "Default template"]
sources:
  - title: "Database templates"
    url: "https://www.notion.com/help/database-templates"
  - title: "Automate work with repeating database templates"
    url: "https://www.notion.com/help/guides/automate-work-repeating-database-templates"
  - title: "Notion releases · 2022-08-11 · Progress bars, default templates and /mermaid"
    url: "https://www.notion.com/releases/2022-08-11"
---

# Database defaults and repeating templates

Defaults choose the content of a new page. Repetition creates pages on a schedule.

1. Open the arrow beside `New` and choose `+ New template`. Name the template and populate blocks and property values.

2. A filled relation points every copy to the same page. Leave it empty when the target varies with each entry.

3. Choose `••• → Set as default` beside the template and select this view or the entire database. Use the dropdown to override it for one page.

![Template — Body + properties · Default — One or all views · Repeat — Interval + start](./assets/diagram.svg)

4. For scheduled copies select `••• → Repeat`. Choose daily, weekly, monthly or yearly, then set the interval, start date and time.

5. Daily templates cannot contain nested templates. Weekly, monthly and yearly templates support up to three levels. Turn off repetition to stop future copies.
