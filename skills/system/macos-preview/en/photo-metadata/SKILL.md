---
name: macos-preview-photo-metadata
title: "Inspect EXIF and remove GPS coordinates"
description: "Read camera metadata and distinguish location removal from a complete metadata cleanup."
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["More Info", "Exif", "TIFF", "GPS", "Remove Location Info"]
sources:
  - title: "View information about PDFs and images · Apple Support"
    url: "https://support.apple.com/guide/preview/view-information-about-pdfs-and-images-prvw9c94f0a4/mac"
  - title: "See where a photo was taken · Apple Support"
    url: "https://support.apple.com/guide/preview/see-where-a-photo-was-taken-prvw19865/mac"
  - title: "Annotate an image · Apple Support"
    url: "https://support.apple.com/guide/preview/annotate-an-image-prvw1501/mac"
---

# Inspect EXIF and remove GPS coordinates

Read camera metadata and distinguish location removal from a complete metadata cleanup.

1. `Tools > Show Inspector` (`⌘I`) → **General Info** shows file size, pixel dimensions, resolution and profile when available.

2. Open **More Info**. **Exif** may include exposure time, aperture and capture date. **TIFF** can show camera make, model or software even for a JPEG.

3. Choose **GPS** or `Tools > Show Location Info`. Scroll to the map and click **Show in Maps**. A dimmed command indicates no location recognized by Preview.

![General · Dimensions  /  GPS · Coordinates  /  Remove · GPS only](./assets/diagram.svg)

4. Use `File > Duplicate` for a sharing copy. In `More Info > GPS` click **Remove Location Info** when available, then save the copy with `⌘S`.

5. Reopen the copy to check GPS. The original, cloud copies and visible landmarks are unaffected. Date, author and camera tags can remain.

6. Preview has no universal strip-all switch. If only the visible pixels are needed, copy a rectangular selection into `File > New from Clipboard` and inspect the new export for residual metadata.
