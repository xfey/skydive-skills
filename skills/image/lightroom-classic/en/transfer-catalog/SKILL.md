---
name: lightroom-classic-transfer-catalog
title: "Export as Catalog and merge changed photos"
description: "Export as Catalog packages selected records for a second computer and reconciles changes on return."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Export as Catalog", "Import from Another Catalog", "Smart Previews"]
sources:
  - title: "How to create and manage catalogs in Photoshop Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/manage-catalogs-and-files/create-catalogs.html"
  - title: "How to transfer photos from a hard drive folder to Photoshop Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/import-photos/import-photos-video-catalog.html"
  - title: "How to use Smart Previews to view and edit photos in Photoshop Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/viewing-photos/lightroom-smart-previews.html"
  - title: "Merging Catalogs - Stage 3 - Using Import from Another Catalog to Merge | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/merging-catalogs-3-import-catalog/"
---

# Export as Catalog and merge changed photos

**File > Export as Catalog** creates a separate database. Select the photos in Grid (**G**) and enable **Export selected photos only** to limit scope.

1. **Export negative files** includes originals. For a smaller offline set choose **Build / Include Smart Previews** and omit negatives. Available previews help browsing.
2. Open the exported **.lrcat** on the second machine with its companion files. After editing, close it and open the main catalog on the receiving machine.

![Main catalog · Travel subset · Merge edits](./assets/controls.svg)

3. Choose **File > Import from Another Catalog** and select the edited catalog. For new photos, copy to a chosen location or add in place if the files already reside on permanent storage.
4. For changed photos choose **Metadata and develop settings only** to retain originals. Enable **Preserve old settings as a virtual copy** to keep both interpretations before importing.
