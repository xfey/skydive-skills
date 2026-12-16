---
name: premiere-pro-productions-project-locks
title: "Productions: Project Locks, Refresh and Source References"
description: "Coordinate read/write access across project files and locate sources referenced from other projects."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Productions", "project locking", "shared storage", "source clips"]
sources:
  - title: "Create a Production in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/collaborate-with-others/collaborate-using-productions/create-a-production.html"
  - title: "Change project lock status in Production"
    url: "https://helpx.adobe.com/premiere/desktop/collaborate-with-others/collaborate-using-productions/change-project-lock-status-in-production.html"
  - title: "Find and edit source clips in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/collaborate-with-others/collaborate-using-productions/find-and-edit-source-clips-in-a-production.html"
---

# Productions: Project Locks, Refresh and Source References

A Production contains separate project files. A write lock applies to one project, allowing different projects to be edited concurrently.

1. Use **File > New > Production** on shared storage or **File > Open Production** for an existing folder. In the **Production** panel a green pencil indicates write access.

2. **Cmd-double-click** (Windows **Ctrl-double-click**) a project to open it read-only. A red lock identifies a project being edited by another user. Read-only projects can still supply source clips.

3. Save changes with **Cmd+S** (Windows **Ctrl+S**). Right-click the project > **Read/Only** to release write access. Choose **Read/Write** when the project is available.

![Project status and edit access](./assets/controls.svg)

4. Right-click a read-only project > **Refresh** to see saved changes. **File > Refresh All Projects** updates the entire Production view.

5. Right-click a timeline clip > **Reveal in Project** to locate its source project. Open that project read/write to change source effects in **Effect Controls** (**Shift+5**).
