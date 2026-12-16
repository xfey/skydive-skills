---
name: notion-form-builder
title: "Form questions, property mapping and conditional logic"
description: "Each form question writes to a database property. Each submission creates one page."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Form", "Question type", "Conditional logic"]
sources:
  - title: "Forms"
    url: "https://www.notion.com/help/forms"
---

# Form questions, property mapping and conditional logic

Each form question writes to a database property. Each submission creates one page.

1. Start with `/form` or add `+ → Form` to an existing database with full access. Select `Create {#} questions` to build from its properties.

2. Click `+` below the last question. In its `••• → Question type` choose text, `Date` or `Multiple choice`. Enable `Required` or `Long answer` where applicable.

3. Disable `Sync with property name` before rewriting a prompt if the column name must stay unchanged. Set selection limits for multi-select, relation or people questions.

![Multiple choice — Branch on answer · Option A — Follow-up A · Option B — Follow-up B](./assets/diagram.svg)

4. On Business or Enterprise use `Add conditional logic` on a multiple-choice question to route different answers to different follow-ups.

5. Customize `Form settings → Submit screen` and use `Preview` to follow each branch. Submitted records appear under `Responses`.
