---
name: github-web-iterations
title: "Iteration lengths, breaks and rolling filters"
description: "Set recurring periods and keep a view focused on the current interval."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Projects v2", "Iteration", "Insert break", "@current"]
sources:
  - title: "GitHub Docs · About iteration fields"
    url: "https://docs.github.com/en/issues/planning-and-tracking-with-projects/understanding-fields/about-iteration-fields"
  - title: "GitHub Docs · Filtering projects"
    url: "https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/filtering-projects"
---

# Iteration lengths, breaks and rolling filters

1. Use the rightmost **+ → New field → Iteration** in a project table. Name the field `Iteration` for the filters below.

2. Set **Starts on** and duration in **days** or **weeks**, then click **Save**. Assign an item by selecting an interval in its cell.

3. Open **… → Settings → Iteration**. **Add iteration** repeats the duration. Use its dropdown to set a different start or length.

![1–14 → Iteration 1 · 15–16 → Break · 17–30 → Iteration 2](./assets/iterations.svg)

4. Click an interval’s dates to select new start and end days, then **Apply**. Hover over the divider above an iteration for **Insert break**.

5. Review subsequent dates and click **Save changes**. A break is a gap between iterations, so no iteration covers those days.

6. Filter with `iteration:@current`, `iteration:@next` or `iteration:@previous`. The relative selection advances without renaming the view.
