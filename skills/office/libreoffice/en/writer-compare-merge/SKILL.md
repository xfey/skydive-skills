---
name: libreoffice-writer-compare-merge
title: "Compare Document and Merge Document"
description: "Recover untracked differences or collect revisions from matching copies."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "Compare Document", "Merge Document", "Track Changes"]
sources:
  - title: "Comparing Versions of a Document"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/guide/redlining_doccompare.html"
  - title: "Merging Versions"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/guide/redlining_docmerge.html"
  - title: "LibreOffice 25.2 · Comparing Versions of a Document"
    url: "https://help.libreoffice.org/25.2/en-US/text/shared/guide/redlining_doccompare.html"
  - title: "LibreOffice 25.2 · Merging Versions"
    url: "https://help.libreoffice.org/25.2/en-US/text/shared/guide/redlining_docmerge.html"
---

# Compare Document and Merge Document

Use **Compare Document** for separately edited versions and **Merge Document** for copies with recorded changes.

1. Open the newer version. Choose `File > Compare Document` in 26.x (`Edit > Track Changes > Compare Document` in 25.x) and select the older original.

2. New passages appear as insertions, missing passages as deletions. Reversing the two files reverses that interpretation.

![Compare · Merge · Manage](./assets/writer-compare-merge.svg)

3. For merging open the original, then `File > Merge Document` in 26.x (`Edit > Track Changes > Merge Document` in 25.x). Select a copy whose untracked text matches the original.

4. Collect the other copies before accepting changes. Use `Edit > Track Changes > Manage` to resolve the resulting list.
