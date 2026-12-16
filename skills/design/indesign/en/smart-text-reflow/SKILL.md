---
name: indesign-smart-text-reflow
title: "Primary text frames and Smart Text Reflow"
description: "Manage automatic page growth, facing-page pairs and empty-page removal as a story changes."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Primary Text Frame", "Smart Text Reflow", "Delete Empty Pages"]
sources:
  - title: "Set up smart text reflow"
    url: "https://helpx.adobe.com/indesign/desktop/add-and-manage-text/add-and-import-text/set-up-smart-text-reflow.html"
  - title: "Create and apply parent pages"
    url: "https://helpx.adobe.com/indesign/desktop/create-and-organize-pages/create-and-manage-parent-pages/create-parent-pages.html"
  - title: "Thread text frames"
    url: "https://helpx.adobe.com/indesign/desktop/add-and-manage-text/add-and-import-text/thread-text-frames.html"
---

# Primary text frames and Smart Text Reflow

A primary text frame carries the main flow when a different parent layout is applied. Smart Text Reflow can extend that flow during editing.

1. **Parent setup.** Open the parent in `Window > Pages`. Select a text frame and use the primary-frame icon near its upper-left corner. Designate one per page. For facing pages thread the left and right primary frames.

2. **Scope.** Enable **Smart Text Reflow** under `InDesign > Preferences > Type` (Windows `Edit > Preferences > Type`). Clear **Limit to Primary Text Frames** to include manually threaded frames on different pages.

![Primary frames · Thread both parent pages · Preserve facing pages · Reflow inserts a pair](./assets/smart-text-reflow.svg)

3. **Insertion.** Choose **Add Pages To** End of Story for insertion immediately after that flow, or End of Section or End of Document. Preserve Facing-Page Spreads inserts pairs in the middle of a facing-page document.

4. **Contraction.** Delete Empty Pages removes a page only if the emptied text frame is its sole page object. Nonprimary threads can gain full-page single-column frames even if earlier ones have several columns.
