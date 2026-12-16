---
name: cinema-4d-take-batch
title: "Marked Takes, render tokens and queue jobs"
description: "Route variants to distinct output paths and choose between immediate rendering and queued scene jobs."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Take Manager", "Marked Takes", "Save", "Render Queue"]
sources:
  - title: "Cinema 4D 2026 · The Take Manager"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/54507.html"
  - title: "Cinema 4D 2026 · Variable Path and File Names (\"Tokens\")"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/54506.html"
  - title: "Cinema 4D 2026 · Render Queue"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/43084.html"
---

# Marked Takes, render tokens and queue jobs

Route variants to distinct output paths and choose between immediate rendering and queued scene jobs.

- In **Take Manager** mark the rows to render. The active take controls editing. The marker column controls batch inclusion. Assign each row a camera and render setting or inherit them.

- Open Render Settings with **⌘B** (Windows **Ctrl+B**). In **Save → File** enter `$prj/$take/$camera_$take`. Tokens expand to the project, take and camera names. Keep sequence numbering enabled.

![Marked Takes (2 jobs) → Save ($prj · $take · $camera) → Render Queue (Start Rendering)](./assets/controls.svg)

- Choose **Render → Takes → Render Marked Takes** for sequential output to Picture Viewer. Render All Takes includes unmarked rows. Use the take token in separate AOV paths too.

- For batch jobs save the project and choose **Render Queue → Add Scene with Marked Takes**. Inspect the Take, frame range and path columns before **Start Rendering**. Queue path overrides take priority.
