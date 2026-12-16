---
name: capcut-timed-text-to-speech
title: "Text to speech generation and timing"
description: "Generate speech phrase by phrase, fix pronunciation in a separate script and retime only the line that overruns."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [Text to speech, narration, timing, pronunciation, dubbing]
sources:
  - title: "How To Do Text To Speech In CapCut PC - Full Guide · GuideRealm"
    url: "https://www.youtube.com/watch?v=KkwKeus5bv4"
  - title: "剪映如何配音(电脑和手机) | 文本转语音 | 文本朗读 · Allen Low"
    url: "https://www.youtube.com/watch?v=BNsttBPMh0c"
  - title: "Text to Speech Online Free | 200+ AI Voices | CapCut TTS"
    url: "https://www.capcut.com/tools/text-to-speech"
---

# Text to speech generation and timing

A separate text clip for each phrase allows independent voice generation. To fit an audio clip to a fixed interval, divide its recorded duration by the available duration to obtain the speed multiplier.

1. Mark target start times with **M**. Use `Text > Add text` for one phrase per marker. Keep display captions separate if the pronunciation script uses phonetic spelling.

2. Select a text clip and open **Text to speech**. Audition a voice, click **Generate speech** and align the first audible waveform to the marker. Reuse the voice across related clips.

![Only the first narration clip changes speed](./assets/tracks.svg)

3. For substantial overruns or mispronunciations, shorten or respell the source phrase and regenerate that clip. Mute or remove the superseded take.

4. For a **3.15 s** take in a three-second slot, set audio **Speed** to **1.05×** and preserve pitch if offered. Hide the script track and leave the correctly spelled captions visible.
