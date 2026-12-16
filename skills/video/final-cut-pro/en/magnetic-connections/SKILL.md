---
name: final-cut-pro-magnetic-connections
title: "Magnetic Timeline connections and overrides"
description: "Move an attachment point or hold a connected clip in project time during an edit."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Primary Storyline", "Connected Clips", "Override Connections"]
sources:
  - title: "Apple · Connect clips"
    url: "https://support.apple.com/guide/final-cut-pro/connect-clips-ver7a77ef9e/mac"
  - title: "Apple · Arrange clips in the timeline"
    url: "https://support.apple.com/guide/final-cut-pro/arrange-clips-in-the-timeline-verc147f195/mac"
  - title: "Apple · Remove clips from projects"
    url: "https://support.apple.com/guide/final-cut-pro/remove-clips-from-projects-verc5d34129/mac"
  - title: "Apple · Final Cut Pro release notes"
    url: "https://support.apple.com/en-us/102825"
---

# Magnetic Timeline connections and overrides

The connection line ties one frame to the primary storyline. Moving its host normally carries that connection along.

1. Select a browser range. Press **Q** to connect its start at the skimmer or playhead, **⇧Q** to backtime its end there.

2. **⌥⌘-click** a different frame in the connected clip to relocate the connection without moving either clip. For a storyline click its gray border.

![Move the connection point · Connected clip / Primary storyline / Original / New](./assets/diagram.svg)

3. Hold the **grave accent** key while dragging or trimming the primary clip to preserve the connected clip’s timing through that edit.

4. Use **⌥⌘Delete** to delete only the selected host. Regular Delete can remove its attachments as well.

5. In version 13, `Clip > Disconnect Connected Clips` (**⌥ + grave accent**) holds the selection across successive edits. Repeat to reconnect.
