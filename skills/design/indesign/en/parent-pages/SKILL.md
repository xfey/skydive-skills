---
name: indesign-parent-pages
title: "Parent Pages, overrides and detached items"
description: "Inherit parent layouts, override individual attributes and break the link for independent page items."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Parent Pages", "Master Pages", "Based On Parent", "Detach from Parent"]
sources:
  - title: "About Parent Pages"
    url: "https://helpx.adobe.com/indesign/desktop/create-and-organize-pages/create-and-manage-parent-pages/about-parent-pages.html"
  - title: "Create and apply parent pages"
    url: "https://helpx.adobe.com/indesign/desktop/create-and-organize-pages/create-and-manage-parent-pages/create-parent-pages.html"
  - title: "Manage parent items"
    url: "https://helpx.adobe.com/indesign/desktop/create-and-organize-pages/create-and-manage-parent-pages/manage-parent-items.html"
---

# Parent Pages, overrides and detached items

**Parent Pages** is the current name for Master Pages. A document page takes one parent, which can inherit another parent.

1. **Hierarchy.** Open `Window > Pages`. Choose **New Parent** in the panel menu. Set **Based On Parent** to A for a B variant. Edits to A pass through B until an attribute is overridden.

2. **Apply Parent.** Choose **Apply Parent to Pages** in the panel menu for a page range, or drag a parent onto one thumbnail. Alternatively select multiple document pages and `⌥`‑click (`Alt`‑click) the parent. Applying [None] removes inherited items.

![Override fill · Position still follows A → B · Detach · No attributes follow the parent](./assets/parent-pages.svg)

3. **Override.** Inherited objects have dotted edges. With Selection, `⌘⇧+Click` (`Ctrl+Shift+Click`) an allowed parent item on the page. Changing its fill leaves its position linked. Use **Remove Selected Local Overrides** to restore inheritance.

4. **Detach from Parent.** Select the overridden item and use the Pages panel’s detach command. **Detach All Objects from Parent** affects overridden items on the targeted spread. To restore a detached item delete the independent copy and reapply the parent.
