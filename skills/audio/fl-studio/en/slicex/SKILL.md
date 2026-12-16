---
name: fl-studio-slicex
title: "Slicex decks, region filters and outputs"
description: "Map drum slices to notes, share articulators and offset each region’s Mixer destination."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Slicex", "Region settings", "Output offset"]
sources:
  - title: "Image-Line · Slicex"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Slicex.htm"
  - title: "Image-Line · Slicex - Articulation Panel"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Slicex%20Articulator.htm"
  - title: "Image-Line · Slicex - Wave Editor"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Slicex%20Editor.htm"
---

# Slicex decks, region filters and outputs

1. Choose `Add > Slicex` and drop a loop on Deck A or B in the Wave Editor. Existing slice markers take priority. Otherwise Slicex detects transients automatically.

2. Move region boundaries to attack starts or use the Regions menu’s auto-slicing options. Right-click a region to hear raw audio. Play its assigned key to hear articulation.

3. In the Piano Roll (**F7**) each mapped pitch triggers a region. Move notes horizontally to retime hits or vertically to substitute slices. Use the plugin keyboard to identify assignments.

![Deck A → Transient slices · Piano Roll → Reordered triggers · OUT +2 → Insert 5 → 7](./assets/diagram.svg)

4. Select the marker under Region settings. Assign FILTER to an ART bank, choose LP, BP or HP, then adjust CUT and RES. Regions sharing that articulator share its settings.

5. In FL Studio 2024–2025, OUT adds a Mixer offset to Slicex’s base track. With Slicex on insert 5, OUT 2 sends the region to insert 7. Leave OUT unset to follow the base track.
