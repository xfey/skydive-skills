---
name: macos-finder-default-app
title: "Open With and file type defaults"
description: "Choose an app for one launch, one document or every file of the same type."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Open With", "Change All", "Name & Extension"]
sources:
  - title: "Choose an app to open a file · Apple Support"
    url: "https://support.apple.com/guide/mac-help/choose-an-app-to-open-a-file-on-mac-mh35597/26/mac/26"
  - title: "Show or hide filename extensions · Apple Support"
    url: "https://support.apple.com/guide/mac-help/show-or-hide-filename-extensions-on-mac-mchlp2304/26/mac/26"
---

# Open With and file type defaults

Choose an app for one launch, one document or every file of the same type.

1. `File > Open With` lets you try an app for one launch. Dragging the file onto a compatible app in Finder or the Dock also opens it once.

2. To keep the choice for this file, select it and open `File > Get Info` (`⌘I`). Expand **Open with** and pick the app.

3. Close the window at this point for a per-file choice. Other documents of the same type retain their current association.

![Open With → One launch · Get Info → Open with → This file · Change All → Entire file type](./assets/diagram.svg)

4. Click **Change All** and confirm to use that app for files of the same type. Repeat with the previous app to change the default back.

5. Check **Kind** and **Name & Extension** if two similar-looking documents still open differently. A PDF and a JPEG can share a preview app but have separate defaults.

6. Changing the association leaves file data intact. To change format, use an app’s export command or Finder’s `Quick Actions > Convert Image` for supported images.
