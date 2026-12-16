---
name: macos-finder-zip-archives
title: "ZIP archive names and folder structure"
description: "Control the top level of an archive and locate the expanded contents."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Compress", "Archive.zip", "Expand"]
sources:
  - title: "Zip and unzip files and folders · Apple Support"
    url: "https://support.apple.com/guide/mac-help/zip-and-unzip-files-and-folders-on-mac-mchlp2528/26/mac/26"
  - title: "If you can’t compress a file or folder · Apple Support"
    url: "https://support.apple.com/guide/mac-help/if-you-cant-compress-a-file-or-folder-on-mac-mchlp2617/mac"
---

# ZIP archive names and folder structure

Control the top level of an archive and locate the expanded contents.

1. Control-click a Finder selection and choose **Compress**. Finder writes a ZIP beside the selected items and leaves the sources in place.

2. Compress one file to append `.zip` to its full name. For a named top-level folder, compress the folder itself from its parent.

3. To put the contents directly at the archive root, open the folder and select the entries together. Multiple items produce **Archive.zip** by default.

![Image.png → Image.png.zip · Photos/ → Photos.zip · A.pdf + B.pdf → Archive.zip](./assets/diagram.svg)

4. Press Return on the ZIP to give it a descriptive name. Keep the `.zip` extension. Finder’s Compress command offers no password field.

5. Double-click the ZIP to expand it. By default the extracted items appear alongside it. A multi-item archive may expand into a containing folder.

6. If compression fails, inspect `⌘I > Sharing & Permissions` for source read access and a writable output folder. Expansion also needs space for the uncompressed data.
