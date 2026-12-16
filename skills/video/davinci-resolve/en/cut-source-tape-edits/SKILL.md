---
name: davinci-resolve-cut-source-tape-edits
title: "Cut Source Tape, Smart Insert and Ripple Overwrite"
description: "Browse a bin continuously and distinguish nearest-cut insertion from duration-changing replacement."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Cut", "Source Tape", "Smart Insert", "Ripple Overwrite"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 559–564, 566–569"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=559"
---

# Cut Source Tape, Smart Insert and Ripple Overwrite

The Cut page’s upper timeline shows the whole edit and the lower timeline shows local detail. The smart indicator marks the edit boundary targeted by Smart Insert.

1. Press **Shift+3**. Select a Media Pool bin and choose `Source Tape` in the viewer. Its virtual sequence follows the bin sort order. Narrow the bin scope to omit unrelated clips.

2. Shuttle with **J K L** and mark a source range with **I** and **O**. Clear timeline marks with **Option+X** (Windows **Alt+X**) while the timeline has focus.

3. Move near a cut and watch the indicator. `Smart Insert` inserts the source at the nearest indicated cut and shifts later material right.

![Smart Insert shifts B and C while Ripple Overwrite replaces B](./assets/diagram.svg)

4. On track 1, `Ripple Overwrite` replaces the clip under the playhead, or just the marked timeline range. The sequence changes by **incoming length − replaced length**.

5. Use `Append` to ignore playhead position and extend the end. `Place on Top` keeps the base cut visible outside the overlay interval.
