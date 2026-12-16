---
name: github-web-project-workflows
title: "Auto-add, status updates and auto-archive"
description: "Set event filters and predict whether existing items will be affected."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Projects v2", "Auto-add", "Auto-archive", "Workflows"]
sources:
  - title: "GitHub Docs · Adding items automatically"
    url: "https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/adding-items-automatically"
  - title: "GitHub Docs · Archiving items automatically"
    url: "https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/archiving-items-automatically"
  - title: "GitHub Docs · Using the built-in automations"
    url: "https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/using-the-built-in-automations"
---

# Auto-add, status updates and auto-archive

1. Open project **… → Workflows → Auto-add to project → Edit**. Under **Filters** select the source repository.

2. Enter `is:issue is:open label:bug` and click **Save and turn on workflow**. Duplicate the workflow for another repository within plan limits.

3. Auto-add evaluates new or updated items. Add existing matches manually with **+ → Add item from repository** for immediate coverage.

![Auto-add → On creation or update · Status → On close or merge · Auto-archive → Includes existing matches](./assets/project-workflows.svg)

4. Check the built-in close and merge workflows. By default they set project **Status** to **Done** when an item closes or a PR merges.

5. Open **Auto-archive items → Edit**. Use `is:closed updated:<@today-14d` for closed items untouched for over two weeks. Project field edits count as updates.

6. **Save and turn on workflow** also archives existing matches. Archived items retain field values and leave active views without deleting repository issues.
