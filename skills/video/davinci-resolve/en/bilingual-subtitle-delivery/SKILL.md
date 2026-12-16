---
name: davinci-resolve-bilingual-subtitle-delivery
title: "Deliver two SRT sidecars and a subtitled review copy"
description: "Export separate subtitle tracks with a clean master and burn only the chosen language into a review file."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: [subtitles, SRT, bilingual, burn-in, render queue]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Editor’s Guide"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Editors-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 187 · Subtitle Controls, p. 4054"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# Deliver two SRT sidecars and a subtitled review copy

Keep languages on separate subtitle tracks. A Text+ title is regular picture content and cannot become an SRT cue through Subtitle Settings.

1. On `Edit` bring each SRT into `Media Pool` and drag it to its own subtitle track at the matching program start. Name the headers **en_US** and **zh_CN**. Switch the eye icon to compare the first and last lines.
2. If both ends are late by the same amount, select all cues on that language track and shift them together. An increasing offset calls for checking the source edit and frame-rate conversion.

![Two language tracks share the same program start and end](./assets/cues.svg)

3. On `Deliver` (**Shift+8**) configure a `Single clip` master. Expand `Video > Subtitle Settings`, check `Export Subtitle` and choose `Format > As a separate file`. Set `Export As > SRT`, check **both** tracks and queue **Master**.
4. Render the clean master and both files. Back on Edit enable only **zh_CN** for review. Check font coverage and line wraps on the longest cue. SRT carries timing and text with limited styling.
5. Return to `Deliver`, name the new output **Review_ZH** and change subtitle format to `Burn into video`. Add a new job. The active track and its styling now become part of the picture.

![Both tracks export separately while only Chinese is burned into the review](./assets/jobs.svg)
