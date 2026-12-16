---
name: final-cut-pro-fcpxml-exchange
title: "FCPXML versioning, metadata and round trips"
description: "Choose the interchange scope, metadata view and XML version for another application."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["FCPXML", "fcpxmld", "metadata view"]
sources:
  - title: "Apple · Use XML to transfer projects"
    url: "https://support.apple.com/guide/final-cut-pro/use-xml-to-transfer-projects-verdbd66ae/mac"
  - title: "Apple · Modify metadata views"
    url: "https://support.apple.com/guide/final-cut-pro/modify-metadata-views-ver397297af/mac"
  - title: "Apple · Relink clips to media files"
    url: "https://support.apple.com/guide/final-cut-pro/relink-clips-to-media-files-ver26f5c8c9/mac"
---

# FCPXML versioning, metadata and round trips

FCPXML describes media references and edit decisions. The receiving system needs access to the actual media.

1. Select a project for one timeline or select events or a library for broader interchange. Choose `File > Export XML`.

2. Choose a Metadata View containing the fields the receiver reads. Create a custom view in the Info inspector before export when required.

![Project interchange · Final Cut Pro / Receiving app / FCPXML + media paths / Returned XML](./assets/diagram.svg)

3. Pick the newest XML version supported by both ends. The export menu offers the current and two preceding versions. Version 1.10 and later use a **.fcpxmld** bundle supporting tracking and Cinematic data.

4. Transfer the intact bundle and media paths. Use `File > Import > XML` for the return and `File > Relink Files > Original Media` for changed roots.

5. Compare timeline start, rate, retimes and compound boundaries against a reference movie. Render unsupported plug-in shots separately.
