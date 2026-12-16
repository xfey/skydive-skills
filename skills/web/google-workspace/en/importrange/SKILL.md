---
name: gws-importrange
title: "IMPORTRANGE connections and access grants"
description: "Link a bounded source range, resolve the first access prompt and limit refresh delays."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Sheets", "IMPORTRANGE", "Allow access"]
sources:
  - title: "IMPORTRANGE"
    url: "https://support.google.com/docs/answer/3093340?hl=en"
---

# IMPORTRANGE connections and access grants

**Sheets → destination spreadsheet → empty cell → IMPORTRANGE**

- Paste the source spreadsheet URL into A1. In B2 enter `=IMPORTRANGE(A1,"'Raw Data'!A1:D500")`. Single quotes enclose a tab name containing spaces.

- Wait for `#REF!`, select the formula cell and click **Allow access**. The initial connection is between these two spreadsheets.

- If the message says you lack permission, open the source URL and request access first. For an expansion error clear the indicated cells in B2:E501.

![Raw Data → A1:D500 · Allow access → File pair · Destination → B2:E501](./assets/diagram.svg)

- After authorization, any destination editor can import other parts of the source. To expose only a subset, connect to a separate file containing just that subset.

- A named range can replace the address, as in `=IMPORTRANGE(A1,"Totals")`. The linked output updates from the source. Edit values in the source file.

- Updates can lag while source calculations finish. Summarize upstream, stay below 10 MB per request and avoid circular links or long chains.
