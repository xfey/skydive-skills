---
name: indesign-metadata-captions
title: "Live and static captions from metadata"
description: "Bind a caption to adjacent image metadata or generate editable text that can wrap across lines."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Captions", "Caption Setup", "Metadata Caption", "Live Caption"]
sources:
  - title: "Create image captions"
    url: "https://helpx.adobe.com/indesign/desktop/indexes-and-references/references-and-bookmarks/create-image-captions.html"
  - title: "Create and manage text variables"
    url: "https://helpx.adobe.com/indesign/desktop/add-and-manage-text/conditional-and-variable-text/create-manage-text-variables.html"
---

# Live and static captions from metadata

A live caption contains a metadata variable. A static caption captures the current field value as ordinary text.

1. **Setup.** Open `Object > Captions > Caption Setup`. Select a metadata field such as Description or File Name. Text Before and Text After add fixed strings around the value.

2. **Position.** Choose alignment, offset, paragraph style and layer. Enable Group Caption With Image to keep the two objects associated when moving them.

![Live caption · New metadata updates the variable · Static caption · Original text remains editable](./assets/metadata-captions.svg)

3. **Live.** Select the image frame and choose `Object > Captions > Generate Live Caption`. Keep the caption adjacent to or grouped with its image. If unresolved, inspect the source metadata and the frame relationship.

4. **Static.** A live variable cannot wrap internally. Choose Generate Static Caption for multiline editing or convert an existing variable via `Type > Text Variables > Convert Variable to Text`. Later image changes leave this copy unchanged.
