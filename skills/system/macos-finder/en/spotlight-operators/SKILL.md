---
name: macos-finder-spotlight-operators
title: "Spotlight keywords, phrases and dates"
description: "Combine metadata fields, quoted phrases and Boolean operators directly in Finder search."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["kind:pdf", "name:", "tag:", "date:", "AND OR NOT"]
sources:
  - title: "Narrow your search results in Finder · Apple Support"
    url: "https://support.apple.com/guide/mac-help/narrow-search-results-in-finder-mh15155/mac"
  - title: "Narrow your search results in Spotlight · Apple Support"
    url: "https://support.apple.com/guide/mac-help/narrow-search-results-in-spotlight-mchl4d69efd3/26/mac/26"
---

# Spotlight keywords, phrases and dates

Combine metadata fields, quoted phrases and Boolean operators directly in Finder search.

1. In Finder press `⌘F`, choose the scope and enter `kind:pdf` to restrict results to PDFs. Add a space and a term to search within that kind.

2. Use `name:"annual plan"` for the exact phrase within filenames. Quoting a phrase keeps its words together. For whole-name equality use the **Name** criterion and **is**.

3. `tag:Review` searches tags. `kind:pdf AND tag:Review` requires both. Use the suggested tag in the search field if a keyword is interpreted as plain text.

![kind:pdf → PDF files · name:"annual plan" → Phrase in filename · NOT tag:Draft → Exclude Draft](./assets/diagram.svg)

4. Use uppercase operators. `name:plan OR name:brief` accepts either, while `kind:pdf NOT tag:Draft` excludes drafts. A leading minus also excludes a term, as in `plan -draft`.

5. `date:>2025-01-01` requests dates after the boundary where ISO dates are recognized. Parsing depends on region. For US dates try `modified:>1/1/2025` to target modifications.

6. To avoid an ambiguous date, click **+** and choose **Created date** or **Last modified date**, then set the comparison and date in the displayed local format.
