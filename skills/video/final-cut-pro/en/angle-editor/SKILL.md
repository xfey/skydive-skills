---
name: final-cut-pro-angle-editor
title: "Angle Editor monitoring and sync repair"
description: "Realign a complete angle or a single recording against a reference frame."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Angle Editor", "Monitoring Angle", "multicam"]
sources:
  - title: "Apple · Sync and adjust camera angles"
    url: "https://support.apple.com/guide/final-cut-pro/sync-and-adjust-camera-angles-ver23c76b1a/mac"
  - title: "Apple · Edit multicam clips"
    url: "https://support.apple.com/guide/final-cut-pro/edit-multicam-clips-ver23c76d65/mac"
---

# Angle Editor monitoring and sync repair

The Angle Editor changes the parent multicam clip. Every cut using it inherits the adjustment.

1. Double-click the multicam clip. Skim the reference angle and press **⇧V** to monitor its picture. Use **⇧A** on an angle to toggle audio monitoring.

2. Park the playhead at the reference cue. On the misaligned angle open the menu beside its name and choose `Sync to Monitoring Angle`.

![Match against the monitoring angle · Reference / Offset angle / Playhead](./assets/diagram.svg)

3. Skim until the left frame matches the reference on the right. Click to move the whole angle, preserving spacing between its recordings. Click `Done`.

4. For waveform alignment use `Sync Angle to Monitoring Angle` from the same menu. To align one recording select only that clip, then choose `Sync Selection to Monitoring Angle`. Leave the monitoring angle unselected.

5. Press **⌘[** to return. Use the Angle Viewer in the project to change the active camera at a cut.
