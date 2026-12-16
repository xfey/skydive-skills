---
name: macos-finder-markup-trim
title: "Quick Look Markup and media trimming"
description: "Annotate a PDF or image and choose which interval of an audio or video clip to keep."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Markup", "Trim", "Revert"]
sources:
  - title: "View and edit files with Quick Look · Apple Support"
    url: "https://support.apple.com/guide/mac-help/preview-a-file-mh14119/26/mac/26"
  - title: "Perform quick actions in the Finder · Apple Support"
    url: "https://support.apple.com/guide/mac-help/perform-quick-actions-in-the-finder-on-mac-mchl97ff9142/26/mac/26"
---

# Quick Look Markup and media trimming

Annotate a PDF or image and choose which interval of an audio or video clip to keep.

1. Press Space on a PDF or image, then click **Markup** in Quick Look. The same editor opens from the Finder shortcut menu under `Quick Actions > Markup`.

2. Use the shape or text tools to add an annotation. Select it to change line weight, color or type style, then click **Done** to save.

3. For a version without annotations, duplicate the file with `⌘D` in Finder before marking it up. An opaque shape can leave underlying PDF text selectable.

![Start handle → Remove leading material · Yellow interval → Keep this section · End handle → Remove trailing material](./assets/diagram.svg)

4. On a supported movie or audio file, press Space and click **Trim**. Drag the two yellow handles inward to define the interval to keep.

5. Click **Play** to test the cut. **Revert** resets the trim before saving. Use a timeline editor for removing an interior section.

6. Click **Done** and choose whether to replace the original or create a new file. Saving a separate file preserves the discarded ends in the source.
