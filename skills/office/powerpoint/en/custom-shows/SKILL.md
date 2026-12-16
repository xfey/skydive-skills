---
name: powerpoint-custom-shows
title: "Custom Slide Shows and show-and-return links"
description: "Define alternate playback orders that share slides and link to a named sequence from an overview."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [Custom Slide Show, Show and return, Hyperlink, Set Up Slide Show]
sources:
  - title: "Create and present a custom show | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/create-and-present-a-custom-show"
  - title: "Add commands to your presentation with action buttons | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/add-commands-to-your-presentation-with-action-buttons"
---

# Custom Slide Shows and show-and-return links

On Mac choose `Slide Show > Custom Show > Custom Slide Show` and click **+** (Windows `Slide Show > Custom Slide Show > Custom Shows > New`). Name the sequence.

1. Select source slides and click **Add**. In **Slides in custom show**, use the arrows to reorder entries. **Remove** drops a reference while keeping its source.

2. Choose the named show under **Custom Slide Show** to run it. To make it the playback range, use `Slide Show > Set Up Slide Show > Show slides > Custom show`.

![Source slides (1 → 2 → 3 → 4) · Custom show (3 → 2) · Show and return (1 → 3 → 2 → 1)](./assets/custom-shows.svg)

3. For a branch, select an object and open `Insert > Action > Mouse Click`. Choose **Link to** (Windows **Hyperlink to**) > **Custom Show**. Select the named show and enable **Show and return**.

4. After the last linked slide, playback resumes at the calling slide. Editing a shared source slide updates every custom show that includes it.
