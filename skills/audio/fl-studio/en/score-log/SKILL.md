---
name: fl-studio-score-log
title: "Recover notes from the Score Logger"
description: "Retrieve recent keyboard or MIDI input into a pattern while preserving channel assignments."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Score Logger", "Dump score log", "MIDI"]
sources:
  - title: "Image-Line · Tools menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/menu_tools.htm"
  - title: "Image-Line · Patterns menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/menu_patterns.htm"
---

# Recover notes from the Score Logger

1. Choose `Patterns > Find next empty` (**F4**) to receive the recovered notes in their own pattern. The toolbar pattern selector sets the destination.

2. Open `Tools > Dump score log to selected pattern`. The running logger captures external MIDI and typing-keyboard performances even when transport recording is off.

3. Choose the last 2, 5, 10, 20 or 30 minutes. The interval reaches backward from the command time. A longer window can include earlier playing.

![30 min → Rolling buffer · Channel A → Selected interval · Channel B → Separate score](./assets/diagram.svg)

4. Open the Channel Rack (**F6**) and inspect each played Channel in the Piano Roll (**F7**). Each receives its own notes in that pattern. Select related phrases together when realigning their timing.

5. The oldest events roll out after 30 minutes. Clear log and restarting FL Studio empty the buffer. Save the project after dumping to retain the recovered scores.
