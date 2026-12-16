---
name: premiere-pro-search-bins-metadata
title: "Search Bins: Metadata Rules and Dynamic Results"
description: "Save a Project panel query and distinguish a live set of matches from a regular bin."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["search bin", "metadata", "Project panel", "Find"]
sources:
  - title: "Search options in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/organize-media/file-organization/search-options-in-premiere.html"
  - title: "Find assets using advanced search in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/organize-media/file-organization/find-assets-using-the-find-dialog.html"
  - title: "Show or hide metadata in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/organize-media/edit-metadata/show-or-hide-metadata-in-premiere.html"
---

# Search Bins: Metadata Rules and Dynamic Results

A search bin lists references to matching project items. The originals stay in their own bins.

1. Press **Shift+1** for **Project**. In List View open the panel menu > **Metadata Display** and expose relevant fields such as **Description** or **Log Note**.

2. Enter text in the Project search box to filter names and searchable metadata. Clear the field to restore the original view.

3. Choose **File > New > Search Bin**. Set the metadata column, operator and value. Use **Contains** for partial text or an exact comparison for identifiers.

![Two conditions on project metadata](./assets/controls.svg)

4. Combine two rules with **And** for the intersection or **Or** for either match. If A matches items 1 and 2 and B matches 2 and 3, only item 2 satisfies both.

5. Importing items or changing their metadata updates membership. Right-click the bin > **Edit Search Bin** to change the rules. Use a regular bin for manual membership.
