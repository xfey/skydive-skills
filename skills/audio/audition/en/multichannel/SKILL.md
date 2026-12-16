---
name: audition-multichannel
title: "Multichannel import and source channel routing"
description: "Import grouped or split channels and remap individual sources and effect inputs."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Source Channel Routing", "Channel Map Editor", "Multichannel"]
sources:
  - title: "Editing multichannels files in Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/importing-recording-and-playing/multichannel-audio-workflow.html"
  - title: "Save and export audio files in Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/saving-and-exporting/saving-exporting-files1.html"
---

# Multichannel import and source channel routing

File channels, clip channels and effect inputs are separate routing stages. Audition supports files with up to 32 channels.

1. Drag a file from **Files** into Multitrack to keep its channels as one clip. Expand the file entry to drag only selected channels.

2. Hold **Option** (Alt) while dragging to split channels or groups onto separate tracks. **⌘⌥** (Ctrl+Alt) conforms the clip to the destination track layout.

![Default drag · One multichannel clip · Option or Alt · Split across tracks · Source routing · Swap input channels](./assets/diagram.svg)

3. Select a placed clip and open `Properties > Source Channel Routing`. Change a radio button to substitute one source for another. The placed clip retains its channel count.

4. In the effect window open **Channel Map Editor > Request Layout**. Choose mono, stereo, 5.1 or a supported custom layout. Map channels to the processor inputs and returns.

5. For separate files use `Edit > Extract Channels to Mono Files` in Waveform. Each opens with its channel name appended.
