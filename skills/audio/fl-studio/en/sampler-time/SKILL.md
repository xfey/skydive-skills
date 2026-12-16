---
name: fl-studio-sampler-time
title: "Sampler pitch and time modes"
description: "Fit samples to beats, decouple pitch from duration and shift formants in real time."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Sampler", "Resample", "Stretch Pro", "e3 Generic"]
sources:
  - title: "Image-Line · Sampler Channel"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/chansettings_sampler.htm"
  - title: "Image-Line · Audio Clips - Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist_audioclip.htm"
---

# Sampler pitch and time modes

1. Click a Sampler Channel in the Channel Rack (**F6**), open the Sample tab and find `Time stretching`. Right-click TIME to choose a beat or bar length for the whole sample.

2. Reset TIME to (none) for native playback length. MUL scales the chosen duration. PITCH transposes the material independently in stretching modes.

3. `Resample` links speed to pitch. At twice the playback speed the sample lasts half as long and rises one octave.

![Resample → Higher → shorter · Stretch → Keep duration · Stretch Pro → Formant control](./assets/diagram.svg)

4. `Stretch` processes in real time. Set a musical length for tempo changes or play different keyboard pitches with equal sample duration.

5. `Stretch Pro` adds Formant. Move it while holding pitch steady to shift the apparent vocal tract size without changing the sung interval.

6. Choose `e3 Generic` for general-purpose offline processing at a fixed tempo. Pitch or time edits can trigger a fresh computation. Use Stretch for continuous tempo automation.
