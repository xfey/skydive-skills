---
name: github-web-project-views
title: "Group, slice, sort and filter project views"
description: "Build saved subsets and see which gestures edit the underlying items."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Projects v2", "Group by", "Slice by", "Sort"]
sources:
  - title: "GitHub Docs · Customizing the table layout"
    url: "https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-table-layout"
  - title: "GitHub Docs · Filtering projects"
    url: "https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/filtering-projects"
  - title: "GitHub Docs · Managing your views"
    url: "https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/managing-your-views"
---

# Group, slice, sort and filter project views

1. In a project table enter `assignee:@me status:"In progress"` in the filter bar. Separate fields combine with AND.

2. Use commas within a field, as in `priority:P0,P1`, to accept either value. `no:priority` selects blank cells and `-status:Done` excludes completed work.

3. **View → Group by** creates sections. Drag an item into another group to update its field value.

![status:Todo,Done → Either status · assignee:@me → My items · no:priority → Missing priority](./assets/project-views.svg)

4. **View → Slice by** opens a side panel of field values. Click a value to narrow the visible set without rewriting the items.

5. Choose **View → Sort**, select a field and adjust direction. **No sorting** returns to manual ordering.

6. Use **Save changes** on the view to publish its configuration. Duplicate a view first when the original filter must remain available.
