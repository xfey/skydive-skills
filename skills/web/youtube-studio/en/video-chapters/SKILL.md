---
name: yt-studio-video-chapters
title: "Manual timestamps and automatic chapters"
description: "Create valid chapter boundaries and control automatic segmentation per video or channel."
app: youtube-studio
app_name: "YouTube Studio"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Chapters", "Timestamps", "Automatic chapters"]
sources:
  - title: "YouTube Help · Video Chapters"
    url: "https://support.google.com/youtube/answer/9884579?hl=en"
---

# Manual timestamps and automatic chapters

**Content → video → Description**

- Write one timestamp and title per line, starting with **00:00**. For example, enter `00:00 Opening`, `00:15 Method` and `01:20 Summary` on separate lines.

- Use at least three timestamps in strictly increasing order. Each chapter must last at least ten seconds, including the final one.

- In this example the video must reach at least **01:30**. After trimming, recalculate the starts against the saved runtime and click **Save**.

![00:00 → Opening · 00:15 → Method · 01:20 → Summary · ≥ 10 s](./assets/diagram.svg)

- Manual chapters override automatic ones. To return to automatic, remove the list and open **Show more → Automatic chapters → Allow automatic chapters**.

- Set future behavior under **Settings → Upload defaults → Advanced settings**. For several existing videos select **Content → Edit → Automatic chapters**.

- Check advanced feature access and active strikes if chapters are missing. Even eligible videos may receive no automatic chapters.
