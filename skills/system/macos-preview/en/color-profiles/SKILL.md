---
name: macos-preview-color-profiles
title: "Soft proofing and assigning color profiles"
description: "Simulate another device or change how saved color values are interpreted."
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Soft Proof with Profile", "Assign Profile", "ColorSync"]
sources:
  - title: "See what an image looks like on another device · Apple Support"
    url: "https://support.apple.com/guide/preview/image-device-prvw1098/mac"
  - title: "Apply a color profile to an image · Apple Support"
    url: "https://support.apple.com/guide/preview/apply-a-color-profile-to-an-image-prvw41540291/mac"
  - title: "View information about PDFs and images · Apple Support"
    url: "https://support.apple.com/guide/preview/view-information-about-pdfs-and-images-prvw9c94f0a4/mac"
---

# Soft proofing and assigning color profiles

Simulate another device or change how saved color values are interpreted.

1. `View > Soft Proof with Profile` lists ColorSync profiles. Choose the target printer or display profile to simulate that device on screen.

2. The proof applies to every image in the window. Compare the same neutral and saturated regions as you switch profiles under consistent lighting.

3. Soft proofing leaves the image data and resolution unchanged. Return to the original viewing setting before judging subsequent color edits.

![Source · RGB  /  Soft proof · Display  /  Assign · File tag](./assets/diagram.svg)

4. Check the embedded profile in `Tools > Show Inspector` (`⌘I`) under **General Info**. If you know the source space of an untagged image, choose `Tools > Assign Profile`.

5. Select the matching source profile and click **OK**. Assignment changes how the same channel numbers are interpreted and can shift visible color.

6. Use `File > Duplicate` to preserve the previous tag. A color-space conversion that preserves appearance requires recalculating values, which assignment alone cannot do.
