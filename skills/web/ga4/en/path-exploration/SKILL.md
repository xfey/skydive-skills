---
name: ga4-path-exploration
title: "Forward paths and reverse paths from an ending point"
description: "Expand subsequent actions or trace the steps immediately before an outcome."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Explore", "Path exploration", "Start over", "Ending point"]
sources:
  - title: "Path exploration"
    url: "https://support.google.com/analytics/answer/9317498?hl=en"
---

# Forward paths and reverse paths from an ending point

**Explore → Path exploration → Start over**

1. For forward analysis drag **Event name** from **Node type** to **Starting point**, then choose `session_start`. Click a node in Step +1 to expand its next actions.

2. For reverse analysis click **Start over** at the top right. Leave Starting point empty. Select **Ending point → Event name → purchase**.

3. Read Step −1 immediately to the left. Click a predecessor to open Step −2 for that branch. Change a column’s node type to page path to inspect navigation.

![Step −2 → view_item → Earlier action · Step −1 → begin_checkout → Prior event · Ending point → purchase → Expand left](./assets/path-exploration.svg)

4. Click a node again to collapse. **+ More** reveals up to 20 nodes per step. Gray end nodes cannot expand. Right-click **Exclude node** for one position or all paths.

5. Switch **Values** from Event count to Total users to deduplicate within nodes. A user can traverse several branches, so their counts can exceed the parent when added.
