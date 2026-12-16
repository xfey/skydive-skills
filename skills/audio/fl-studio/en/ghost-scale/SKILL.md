---
name: fl-studio-ghost-scale
title: "Ghost channels and scale snapping"
description: "Compare parts in one pattern and distinguish highlighted lanes from pitch constraints."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Ghost channels", "Scale highlighting", "Snap to scale"]
sources:
  - title: "Image-Line · Piano roll Menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/pianoroll_menu.htm"
  - title: "Image-Line · Piano roll"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/pianoroll.htm"
---

# Ghost channels and scale snapping

1. In the Piano Roll (**F7**), choose `View > Ghost channels` (**⌥V**, **Alt+V**) to show other scores in the current pattern as faint notes.

2. Double right-click a ghost note to switch to its Channel. Toggle `Editable ghosts` with **⌥⌘V** (**Ctrl+Alt+V**) for direct edits across channels.

3. Open `View > Scale highlighting`. Right-click a root then a scale to keep the menu open. Shading marks allowed pitches while leaving existing notes intact.

![Other channel → Ghost reference · Current channel → Editable score · Snap to scale → Constrained moves](./assets/diagram.svg)

4. Right-click the toolbar’s `Snap to scale` note icon to choose tonic and scale. Left-click it to constrain newly drawn or vertically moved notes.

5. Existing out-of-scale pitches stay put until moved. Disable the note icon for chromatic movement. The magnet still controls horizontal time snapping.
