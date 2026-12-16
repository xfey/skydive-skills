---
name: obsidian-audio-recorder
title: "Audio recorder files and playback embeds"
description: "Start and stop recording, choose attachment storage and reuse the saved audio in other notes."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Audio recorder", "Start/stop recording", "Default location for new attachments"]
sources:
  - title: "Obsidian Help · Audio recorder"
    url: "https://help.obsidian.md/plugins/audio-recorder"
  - title: "Obsidian Help · Attachments"
    url: "https://help.obsidian.md/attachments"
  - title: "Obsidian Help · Embed files"
    url: "https://help.obsidian.md/embeds"
---

# Audio recorder files and playback embeds

**Audio recorder** creates an audio attachment and appends a player to the active note when recording stops.

1. Enable `Settings > Core plugins > Audio recorder`. Set `Settings > Files and links > Default location for new attachments` before recording to choose where the audio file will live.

2. Open the receiving note. Run **Start recording audio** via `⌘P` (`Ctrl+P`). Allow microphone access if the operating system prompts for it.

![From microphone input to a reusable file](./assets/audio-recorder.svg)

3. Return to the intended note before **Stop recording audio**. The embed appears at the end. Move its Markdown line to position the player elsewhere.

4. Use `![[` in another note to select the actual recording, including its extension. Remove only the `!` for a compact link. Assign recording commands in `Settings > Hotkeys` for keyboard control.
