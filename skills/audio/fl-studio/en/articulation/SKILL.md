---
name: fl-studio-articulation
title: "Articulate, Quick legato and Glue"
description: "Close gaps, vary note gates and join repeated pitches without retriggering."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Articulator", "Quick legato", "Glue"]
sources:
  - title: "Image-Line · Piano roll Menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/pianoroll_menu.htm"
  - title: "Image-Line · Piano roll"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/pianoroll.htm"
---

# Articulate, Quick legato and Glue

1. In the Piano Roll (**F7**), **⌘-drag** (**Ctrl+drag**) a box around the phrase. Include the following onset if it should define the previous note’s end.

2. `Tools > Quick legato` (**⌘L**, **Ctrl+L**) extends or trims lengths toward the next start. Each note retains its attack and pitch.

3. Open `Tools > Articulate` (**⌥L**, **Alt+L**). Adjust the length multiplier for shorter gates or overlapping notes, listening to the instrument’s release.

![Short gates → Four attacks · Legato → Touching ends · Glue → Three attacks](./assets/diagram.svg)

4. For a sustained pitch, select touching notes on the same key and use `Tools > Glue` (**⌘G**, **Ctrl+G**). The interior attack boundaries disappear.

5. Keep repeated attacks separate when each needs its own velocity. For a single boundary, drag the note’s right edge with **⌥** (**Alt**) to bypass time snap.
