---
name: sketch-workspace-sharing
title: "Workspace links and handoff access"
description: "Link to a document, frame or exact canvas position and scope browser review and downloads."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Workspace", "Share", "permissions", "Copy Link"]
sources:
  - title: "Sharing a document via link or email"
    url: "https://www.sketch.com/docs/sharing-and-collaborating/sharing-and-viewing-documents/sharing-a-document/"
  - title: "Managing share settings"
    url: "https://www.sketch.com/docs/sharing-and-collaborating/sharing-and-viewing-documents/managing-share-settings/"
  - title: "Export"
    url: "https://www.sketch.com/docs/developer-handoff/export/"
---

# Workspace links and handoff access

For a Workspace document choose **toolbar → Share → Copy Link**. In the Workspace window, right-click its thumbnail for **Copy Link**.

- Press **⇧⌘C** with one top-level frame selected for a frame URL. Clear the selection first for a link to the current page.

- For exact zoom and pan, position the web canvas and right-click → **Copy Link from Position**. This captures a viewport within the document.

![Document, frame and viewport links point to increasingly specific locations](./assets/workspace-sharing.svg)

- In the web app open **Share** on the document. Choose **View** for browser review or **Edit** for collaborators changing the design. Copying a URL leaves access unchanged.

- Under **Everyone (No Access)**, public access starts at **Cannot access the document**. Workspace administrators can disable public links entirely.

- For developer downloads check **Can download and inspect**. Commenting has a separate permission for public links. Batch downloads also need exportable layers or slices.
