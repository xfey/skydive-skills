---
name: ableton-live-collect-files
title: "Collect All and Save with missing file repair"
description: "Inspect Set references, relink missing media and copy external assets into a portable project."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Collect All and Save", "Manage Files", "Missing Files"]
sources:
  - title: "Ableton · Live 12 · Managing Files and Sets"
    url: "https://www.ableton.com/en/live-manual/12/managing-files-and-sets/#collecting-external-files"
  - title: "Ableton · Live 12 · Computer Audio Resources and Strategies"
    url: "https://www.ableton.com/en/live-manual/12/computer-audio-resources-and-strategies/"
---

# Collect All and Save with missing file repair

A Live Set can refer to samples outside its project. Collecting copies referenced media into the project folder.

1. Save the Set in its own project. Open `File > Manage Files > Manage Set > View Files` and expand entries to see the clips or instruments using them.

2. Under `Missing Files` click `Locate`. Point `Automatic Search` to the source folder and click `Go`. Resolve multiple candidates before collecting.

3. Use `External Files` to select specific sources and confirm with `Collect and Save`. Use `Manage Project` for a review spanning several Sets.

![Project portability](./assets/diagram.svg)

4. Choose `File > Collect All and Save` to collect the current Set’s external references. Include library and Pack content when unavailable at the destination.

5. Transfer the entire project folder. Third-party plug-ins still require installation. Freeze dependent tracks before transfer for playback without the devices.
