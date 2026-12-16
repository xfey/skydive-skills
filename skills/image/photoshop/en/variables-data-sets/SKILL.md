---
name: photoshop-variables-data-sets
title: "Variables, CSV data sets and per-record PSD export"
description: "Bind text, pixel content and visibility to named columns, preview records and export layered files."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Variables, Data Sets, CSV, Pixel Replacement, automation]
sources:
  - title: "Create data-driven graphics in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/automate-tasks/data-driven-graphics/create-data-driven-graphics.html"
  - title: "Import variable data sets in Photoshop on desktop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/automate-tasks/data-driven-graphics/import-variable-data-sets-from-external-files.html"
---

# Variables, CSV data sets and per-record PSD export

A variable binds a layer property to one field. A data set supplies one value for each variable. Each CSV row after the header defines a data set.

1. Open `Image > Variables > Define`. Select a type layer for **Text Replacement**, a pixel layer for **Pixel Replacement**, or a layer for **Visibility**. Use names without spaces.
2. For pixel replacement, **Fit** preserves the entire image inside the original bounds. **Fill** covers the bounds proportionally. Set alignment and **Clip to Bounding Box** to trim overflow.
3. Match the CSV header to the variable names, for example `label,photo,sale`. A row like `Moss,moss.jpg,true` supplies text, a relative file path and a visibility flag. Quote fields containing commas.

![Data set preview · Template, Visibility on, Visibility off](./assets/diagram.svg)

4. Choose `File > Import > Variable Data Sets`. Use the first column for data set names when labels are unique. Preview each row in `Image > Variables > Data Sets`.
5. Choose `File > Export > Data Sets as Files`. Include the data set name in the filename and export all sets as PSD.

![CSV header · label, photo, sale](./assets/settings.svg)
