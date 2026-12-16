---
name: lightroom-classic-capture-time-gpx
title: "Capture time offsets and GPX auto-tagging"
description: "Edit Capture Time shifts a batch by one interval so Map can pair exposures with tracklog positions."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Edit Capture Time", "Map", "GPX", "Tracklog"]
sources:
  - title: "Metadata basics and actions in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/organize-photos-in-lightroom-classic/metadata-basics-actions.html"
  - title: "Work with the Map module in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/maps/maps-module.html"
---

# Capture time offsets and GPX auto-tagging

**Metadata > Edit Capture Time** works on a batch in Library Grid (**G**). Filter by camera first and make the frame with a known time active.

1. Choose **Adjust to a specified date and time** and enter the corrected reference. **Change All** preserves the intervals between shots. In Loupe only the active photo changes.

2. For whole-hour errors use **Shift by set number of hours**. To reverse a correction choose **Metadata > Revert Capture Time to Original**.

![09:00 · + 01:30 · 10:30 · GPS](./assets/controls.svg)

3. Open **Map > Tracklog > Load Tracklog** and choose a GPX file. **Set Tracklog Time Offset** aligns track and camera clocks without a second change to capture times.

4. Select Filmstrip frames and choose **Map > Tracklog > Auto-Tag Selected Photos**. Check the time span of the log for unplaced frames. Drag unmatched thumbnails to the map manually.
