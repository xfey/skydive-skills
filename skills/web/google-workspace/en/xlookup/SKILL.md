---
name: gws-xlookup
title: "XLOOKUP exact, approximate and reverse matches"
description: "Choose a lookup direction, supply a missing value and return several columns from one match."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Sheets", "XLOOKUP", "Match mode"]
sources:
  - title: "XLOOKUP function"
    url: "https://support.google.com/docs/answer/12405947?hl=en"
---

# XLOOKUP exact, approximate and reverse matches

**Sheets → E2 for the key → F2 for XLOOKUP**

- `=XLOOKUP(E2,A2:A100,B2:C100,"Missing")` looks for the key in A and expands the matching B and C values into F and G.

- Use a single lookup column or row. Keep the matching dimension of the result range equal in length. The return columns can sit to the left of the key.

- The fourth argument replaces a missing match. Omit it for `#N/A`. Check numeric versus text keys before assuming a key is absent.

![Keys 10 · 20 · 30 → Lookup 24 · Match mode −1 → 20 · Match mode +1 → 30](./assets/diagram.svg)

- The fifth argument controls matching. `0` is exact, `-1` falls back to the next smaller value, `1` to the next larger, and `2` enables wildcards.

- `=XLOOKUP(E2,A2:A100,B2:B100,"Missing",0,-1)` searches last to first. Use it for the latest entry only when rows are in chronological order.

- For binary search use sixth argument `2` on ascending keys or `-2` on descending keys. Unsorted input can yield unreliable results.
