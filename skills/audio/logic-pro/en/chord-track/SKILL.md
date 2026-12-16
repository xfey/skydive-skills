---
name: logic-pro-chord-track
title: "Chord track entry and local chord overrides"
description: "Enter a harmonic grid and choose global or region chords independently for each Session Player region."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Chord Track", "Region Chords", "Pitch Source"]
sources:
  - title: "Apple · Logic Pro · Add and delete chords"
    url: "https://support.apple.com/guide/logicpro/add-and-delete-chords-lgcpae2172e3/mac"
  - title: "Apple · Logic Pro · Choose which chords a Session Player region follows"
    url: "https://support.apple.com/guide/logicpro/choose-chords-a-session-player-region-lgcp87927044/mac"
  - title: "Apple · Logic Pro · Edit chords"
    url: "https://support.apple.com/guide/logicpro/edit-chords-lgcp5bdc8ead/mac"
---

# Chord track entry and local chord overrides

The global Chord track can drive several players. Region chords travel with one performance and can diverge from that grid.

1. Choose `Track > Global Tracks > Show Chord Track`. Put the playhead at the first change and click **+** in the Chord header.

2. Double-click the chord for `Edit Chord`. Choose its root, quality, extensions and bass. A different bass creates a slash chord.

3. Press **Tab** to advance by Snap. With Smart snapping it advances by a bar. Leaving the chord unchanged extends it.

![Two harmonic sources](./assets/diagram.svg)

4. Select a melodic Session Player region and open `Region inspector > Pitch Source > Chord Track`. Edits in the global lane now change that region’s harmony.

5. For a local variation, add chords with the Pencil inside the Session Player Editor. Set `Pitch Source` to `Region Chords` to use them without changing other players.
