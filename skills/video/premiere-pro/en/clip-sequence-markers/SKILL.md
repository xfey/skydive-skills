---
name: premiere-pro-clip-sequence-markers
title: "Markers: Clip and Sequence Scope, Duration and Cue Types"
description: "Set point or range markers and distinguish comments, chapters, segmentation and legacy Flash cue points."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["clip marker", "sequence marker", "chapter", "Flash Cue Point"]
sources:
  - title: "Markers overview in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/organize-media/apply-labeling/overview-of-markers.html"
  - title: "Add markers to clips in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/organize-media/apply-labeling/add-a-marker-to-a-clip.html"
  - title: "Find, move, and delete markers in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/organize-media/apply-labeling/find-move-and-delete-markers.html"
---

# Markers: Clip and Sequence Scope, Duration and Cue Types

A clip marker follows its source frame. A sequence marker lives on the sequence ruler.

1. Open the source in **Source Monitor** and press **M** for **Markers > Add Marker**. Instances that include this frame display the marker.

2. For a sequence marker, focus the timeline, deselect clips and press **M**. **Markers > Ripple Sequence Markers** lets sequence cues move with ripple edits.

3. Open **Window > Markers** and double-click a marker. Set name, color and **Duration**. Zero marks a point. A positive duration spans a range.

![Marker attachment and duration](./assets/controls.svg)

4. Use **Comment** for notes, **Chapter Marker** for supported navigation, **Segmentation Marker** for timed sections or **Flash Cue Point** for legacy ActionScript metadata. Export support depends on format.

5. Jump forward with **Shift+M** or back with **Shift+Cmd+M** (Windows **Ctrl+Shift+M**). The Markers panel displays source timecode for a loaded source and sequence timecode for timeline selections.
