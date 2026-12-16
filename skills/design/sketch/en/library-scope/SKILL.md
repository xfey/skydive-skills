---
name: sketch-library-scope
title: "Local, Workspace and document Libraries"
description: "Enable shared assets globally or per document and distinguish source editing from unlinking."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Libraries", "Workspace", "Document Libraries", "Unlink"]
sources:
  - title: "Creating and Adding Libraries"
    url: "https://www.sketch.com/docs/libraries/creating-and-adding-libraries/"
  - title: "Document Libraries"
    url: "https://www.sketch.com/docs/interface-and-settings/document-settings/document-libraries/"
  - title: "Library components"
    url: "https://www.sketch.com/docs/libraries/library-components/"
---

# Local, Workspace and document Libraries

Open a local or Workspace document and choose **File → Add as Library**. For an existing Library use **File → Enable Library**.

- In **Sketch → Settings → Libraries** (⌘, then Libraries), tick Workspace Libraries to make them available across documents.

- For a local .sketch file click **Add Local Library** or drag it into this pane. The file is the source for future updates.

![An app-level library reaches both files while a document library reaches one](./assets/library-scope.svg)

- To narrow availability open **Document Settings → Libraries** (⇧⌘,). Tick a Workspace Library and browse it under **Insert → Document Libraries** in that file.

- On an instance use **Layer → Edit in Library** (⌘Return) to visit its source. Missing, third-party or read-only Libraries can disable this action.

- **Unlink from Library** copies the source locally and relinks all its instances in this document. They stop receiving upstream changes.
