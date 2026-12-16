---
name: final-cut-pro-transcript-visual-search
title: "Transcript Search and Visual Search filters"
description: "Find spoken phrases and visible actions across analyzed media."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "12+"
category: video
lang: en
os: [macos]
tags: ["Transcript Search", "Visual Search", "analysis"]
sources:
  - title: "Apple · Find clips and projects"
    url: "https://support.apple.com/guide/final-cut-pro/find-clips-and-projects-ver65764b45/mac"
  - title: "Apple · Video analysis options"
    url: "https://support.apple.com/guide/final-cut-pro/video-analysis-options-verb6acc101/mac"
  - title: "Apple · Create Smart Collections"
    url: "https://support.apple.com/guide/final-cut-pro/create-smart-collections-ver2833eb5b/mac"
  - title: "Apple · Final Cut Pro release notes"
    url: "https://support.apple.com/en-us/102825"
---

# Transcript Search and Visual Search filters

Final Cut Pro 12 introduced these search categories. Both require Apple silicon. Analysis runs in the background and language support varies by version.

1. Select the event and click the browser magnifier. Type a phrase and change the search field menu from `All` to `Transcript` to exclude names and notes.

2. Use `Includes` for exact words or `Is Related To` for similar phrases. For multichannel clips only the first channel supplies speech analysis.

![Browser search categories · Search / Transcript · speech / Visual · action / All Text · metadata](./assets/diagram.svg)

3. Choose `Visual` and describe the object and movement. Skim the returned ranges and mark only the usable span with **I** and **O**.

4. Use **⌘F** and add a Text rule with Transcript or Visual, then combine with a rating. Save as a Smart Collection to include later matches.

5. Set the speech language in `Final Cut Pro > Settings > Import > Transcription`. Check analysis with **⌘9**. For compound clips search the original media.
