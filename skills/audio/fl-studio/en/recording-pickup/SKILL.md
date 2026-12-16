---
name: fl-studio-recording-pickup
title: "Recording inputs and pickup points"
description: "Capture interface audio alone or include routed signals, effects, EQ and fader moves."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Audio recording", "External input", "Post FX", "Monitoring"]
sources:
  - title: "Image-Line · Audio Recording"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/recording_audio.htm"
  - title: "Image-Line · Mixer Track Effects"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer_trackprops.htm"
---

# Recording inputs and pickup points

1. In the Mixer (**F9**) choose the insert’s IN menu. Select one mono interface input for a single microphone or a stereo pair for two related inputs. Click the recording pickup selector beside IN.

2. External input only (EXT) captures the interface signal. Set level at the interface. External and mixer input (MIX) adds internally routed audio before slot 1.

3. Post effects (FX) prints the insert stack. Post EQ (EQ) includes the built-in Track EQ as well. Both are upstream of the track level fader.

![EXT → Interface only · MIX → Before slot 1 · POST → FX → EQ → Fader](./assets/diagram.svg)

4. Post level and panning (LVL) follows fader and pan. Post track (POST) includes track mute too. Muting a POST source can therefore print silence.

5. Set Monitor external input to When armed, or Off for interface direct monitoring. Arm the disk icon and choose `Record > Audio, into the Playlist as an audio clip`.
