---
name: lightroom-classic-relink-folders
title: "Missing folders, file links and folder synchronization"
description: "Find Missing Folder repairs stored paths for a whole branch while retaining its catalog edits."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Folders", "Missing Photos", "Locate", "Synchronize Folder"]
sources:
  - title: "How to find missing photos in Photoshop Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/manage-catalogs-and-files/locate-missing-photos.html"
  - title: "How to create and manage folders in Photoshop Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/manage-catalogs-and-files/create-folders.html"
  - title: "How to create and manage catalogs in Photoshop Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/manage-catalogs-and-files/create-catalogs.html"
  - title: "The Dangers of Synchronize Folder | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/synchronize-folder/"
---

# Missing folders, file links and folder synchronization

**Library > Folders** marks missing folders with **?**. If a whole drive is absent, reconnect it and restore its mount name or Windows drive letter first.

1. Right-click the highest missing parent and choose **Find Missing Folder**. Point to the corresponding folder itself. Unchanged subpaths reconnect together.
2. If the old path is still online, **Update Folder Location** redirects records to a moved or copied tree. It leaves both disk trees in place.

![Old path · ? · Relink parent · Children online](./assets/controls.svg)

3. For a single **!** in Grid (**G**), click the badge, choose **Locate** and match the filename. Enable **Find nearby missing photos** for adjacent files.
4. **Library > Find All Missing Photos** lists remaining breaks. **Synchronize Folder** scans for additions and removals. Reimporting a moved original can create a fresh record without the old edits.
