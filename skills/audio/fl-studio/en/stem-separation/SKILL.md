---
name: fl-studio-stem-separation
title: "Extract stems from sample"
description: "Separate a mixed file into drums, bass, vocals and instruments with independent routing."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Extract stems from sample", "Stem separation", "Vocals"]
sources:
  - title: "Image-Line · Stem Separation"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist_stemseparation.htm"
  - title: "Image-Line · The Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist.htm"
---

# Extract stems from sample

1. In the Playlist (**F5**) click the Audio Clip menu at upper left > `Extract stems from sample`. The first run requests the separation model download.

2. Under Stems to extract select Drums, Bass, Vocals or Instruments in the four-stem model. Right-click a checkbox to isolate just one output.

3. Under When done choose Mute source clip to hear the result without doubling. Mute source track silences other clips on that row too.

![Mixed clip → One waveform · Extraction → Four components · Routing → Individual inserts](./assets/diagram.svg)

4. Group playlist tracks nests results under the parent row. Assign to new mixer tracks gives each component its own insert for processing.

5. Click Extract. Solo the new rows to hear leakage between similar sounds. These estimates come from the mixed waveform. For discrete existing inserts use Export > Split mixer tracks.
