---
name: lightroom-classic-smart-collections
title: "Smart Collection rules and nested matches"
description: "Smart Collections recalculate membership as metadata changes and can combine AND, OR and exclusion groups."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Smart Collection", "Match", "Keywords", "Target Collection"]
sources:
  - title: "How to create photo collections in Lightroom Classic?"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/organize-photos-in-lightroom-classic/photo-collections.html"
  - title: "Smart Collections criteria in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/organize-photos-in-lightroom-classic/smart-collections-criteria-in-lightroom-classic.html"
  - title: "Why use collections to organize photos? | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/collections-organize-photos/"
---

# Smart Collection rules and nested matches

**Library > New Smart Collection** or **Collections > + > Create Smart Collection** opens the rule editor. Give the search a name and choose a set to contain it.

1. Choose **Match all** for an intersection, **any** for alternatives or **none** to exclude every matching record. Add rows with **+**.
2. Hold **Option** (Windows **Alt**) to change **+** to **#**. Click to nest an **any** group under **all**, combining a rating threshold with two alternative file types.

![Rating ≥ 4 · RAW or DNG · Match all](./assets/controls.svg)

3. The search spans the catalog. Add a **Folder** rule to limit scope. Double-click the collection to revise the query. Change the relevant metadata to remove a match.
4. For manual picks, right-click a regular collection and choose **Set as Target Collection**. **B** toggles membership. Dragging thumbnails cannot override a smart rule.
