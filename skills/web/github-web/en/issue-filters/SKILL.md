---
name: github-web-issue-filters
title: "Issue search and triage filters"
description: "Find unplanned work, exclude labels and check which issues have linked pull requests."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Issues", "assignee:", "label:", "linked:pr"]
sources:
  - title: "GitHub Docs · Filtering and searching issues and pull requests"
    url: "https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/filtering-and-searching-issues-and-pull-requests"
  - title: "GitHub Docs · Searching issues and pull requests"
    url: "https://docs.github.com/en/search-github/searching-on-github/searching-issues-and-pull-requests"
---

# Issue search and triage filters

1. Open **Issues** (`g i`). Replace the filter with `is:issue is:open`. From global search add `repo:OWNER/REPO` and select **Issues**.

2. `author:@me` finds issues you opened. `assignee:@me` finds those assigned to you. Substitute a login without the leading @ for someone else.

3. Combine `label:bug -label:duplicate` to exclude duplicates. Quote labels with spaces as `label:"help wanted"`.

![is:issue is:open → Open issues · label:bug -label:duplicate → Exclude duplicates · no:milestone linked:pr → Unscheduled with PR](./assets/issue-filters.svg)

4. Use `no:milestone` for missing milestones or `no:assignee` for unassigned work. Multiple distinct conditions narrow the result.

5. `linked:pr` keeps issues linked to a PR that may close them. `-linked:pr` finds the opposite set. A mention alone may not establish this link.

6. Add `sort:updated-asc` for the least recently updated first. Copy the resulting URL to share the live query.
