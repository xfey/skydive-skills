---
name: fl-studio-track-mode
title: "Instrument Tracks and Audio Tracks"
description: "Link Playlist headers to instruments and Mixer inserts or restore free arrangement."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Track mode", "Instrument track", "Audio track"]
sources:
  - title: "Image-Line · The Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist.htm"
  - title: "Image-Line · Channel Rack & Step Sequencer"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/channelrack.htm"
---

# Instrument Tracks and Audio Tracks

1. In the Playlist (**F5**) right-click a track header and open `Track mode`. Unassigned rows can hold patterns, audio and automation together. Each source retains its routing.

2. Choose `Instrument track` and a generator, or drop a generator preset on the header. FL Studio links the Channel, Playlist track and Mixer insert.

3. Choose `Instrument track > Use existing` to associate a loaded Channel. Rename or recolor the linked track to propagate the change across the group.

![Unassigned → Mixed clip types · Instrument → Channel → Insert · Audio → Shared insert](./assets/diagram.svg)

4. `Audio track` asks for a Mixer destination. Clips dropped there inherit that insert. Recording from the associated input places takes on the linked track.

5. Drop a sample on the header to choose its role. As an Audio Track it becomes timeline audio. As an Instrument Track it loads in a Sampler for note triggering.

6. Return to `Track mode > Unassigned` to break the association. Inspect the Channel’s Mixer selector separately when rerouting existing material.
