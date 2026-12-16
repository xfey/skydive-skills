---
name: yt-studio-claim-edits
title: "Trim claimed material, replace or erase a song"
description: "Remove a claimed interval in place while preserving the existing URL, views and comments."
app: youtube-studio
app_name: "YouTube Studio"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Content ID", "Replace song", "Erase song", "Mute song"]
sources:
  - title: "YouTube Help · Remove claimed content from videos"
    url: "https://support.google.com/youtube/answer/2902117?hl=en"
  - title: "YouTube Help · Trim your videos"
    url: "https://support.google.com/youtube/answer/9057455?hl=en"
---

# Trim claimed material, replace or erase a song

**Content → Restrictions → Copyright → See details → Take action**

- Select the specific claim and inspect all matched ranges. Available actions depend on the asset. Keep a copy before saving because editor changes are permanent.

- Choose **Trim out segment** to remove picture and sound together. Adjust boundaries and preview the join. Leaving even a small matching section can keep the claim active.

- For music choose **Replace song**, audition an Audio Library track and click **Add**. Move and extend it to cover the entire claimed range, using additional songs if needed.

![Trim out segment → Remove picture + sound · Replace song → Cover full match · Erase song → Preserve speech if possible](./assets/diagram.svg)

- Under **Erase song** choose song-only removal to retain speech and effects where possible. Older dialogs call this **Mute song only (beta)**. Separation can fail.

- For a more complete mute choose **Mute all sound in the claimed segments**. Dialogue in those intervals will also disappear. Preview before **Save**.

- Wait for processing and reopen **Restrictions**. A fully removed match can release that claim automatically. Separate claims still require their own resolution.
