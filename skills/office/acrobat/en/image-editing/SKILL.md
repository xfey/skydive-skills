---
name: acrobat-image-editing
title: "Image geometry and external editing"
description: "Distinguish page placement, source replacement and an external editor round trip."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Edit using", "Crop image", "Replace image", "Photoshop"]
sources:
  - title: "Modify images"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/edit-images-or-objects/modify-image.html"
  - title: "Edit images with external applications"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/edit-images-or-objects/edit-outside-acrobat.html"
---

# Image geometry and external editing

Distinguish page placement, source replacement and an external editor round trip.

1. Select `Edit` and click the image itself. **Crop image** exposes handles for its visible area. Drag a corner of the ordinary selection to resize the placed object. Rotating the image affects only that object.

2. Choose **Replace image** to swap the artwork. Check the new proportion against its frame. **Arrange objects** changes stacking where items overlap. **Align objects** uses the selected objects as references.

![Crop image → Visible portion · Replace image → New pixels · Edit using → Save → PDF](./assets/image-editing.svg)

3. For pixel work, choose `Adjust objects > Edit using` and select an installed editor such as Photoshop. Keep the opened temporary document’s dimensions and format for a predictable return.

4. Use `⌘S` (Windows `Ctrl+S`) in the external editor and return to Acrobat. Saving to a different name breaks the round trip. Save the updated PDF separately to persist the change.
