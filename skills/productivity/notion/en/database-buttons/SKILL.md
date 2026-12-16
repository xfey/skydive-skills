---
name: notion-database-buttons
title: "Database button properties and current-page variables"
description: "One button definition is shared by all rows. Each click supplies its own page context."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Button", "This page", "Edit automation", "Define variables"]
sources:
  - title: "Database buttons"
    url: "https://www.notion.com/help/database-buttons"
  - title: "Buttons"
    url: "https://www.notion.com/help/buttons"
  - title: "Make work more efficient with database button properties"
    url: "https://www.notion.com/help/guides/make-work-more-efficient-database-button-property"
---

# Database button properties and current-page variables

One button definition is shared by all rows. Each click supplies its own page context.

1. Open `Edit properties → New property → Button`. Set the button label, then choose `Edit automation → New action`.

2. Start with `Show confirmation`. Use `Define variables` and `@` or `∑` to capture a value from the clicked page before later changes.

3. Use `Edit pages in → This page` for the clicked row. Select a database and filter instead to edit a different set of pages.

![This page — Clicked row · Add page to — Relate to source · Open page or URL — New page](./assets/diagram.svg)

4. In `Add page to`, choose a destination with a relation back to this database. Assign the dynamic `This page` reference to that relation instead of picking a fixed record.

5. Finish with `Open page or URL` targeting the newly added page and click `Save`. Users with content editing access can run the button. Editing its definition requires database edit access.
