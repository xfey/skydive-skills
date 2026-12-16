---
name: yt-studio-podcast-rss
title: "RSS podcast ingestion and episode replacement"
description: "Verify a feed, avoid duplicate imports and replace a corrected recording."
app: youtube-studio
app_name: "YouTube Studio"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Channel", "RSS feed", "Initial import", "Publish"]
sources:
  - title: "YouTube Help · Deliver podcasts using an RSS feed"
    url: "https://support.google.com/youtube/answer/13525207?hl=en"
  - title: "YouTube Help · Publish or disconnect episodes from an RSS feed"
    url: "https://support.google.com/youtube/answer/13973017?hl=en"
---

# RSS podcast ingestion and episode replacement

**Content → Podcasts → Details → Connect to RSS feed**

- Where RSS delivery is available, open an existing show's **RSS settings** or choose **Create → New podcast** and the RSS submission option for a new show.

- Enter the feed URL. Retrieve the verification code from the address in the feed, enter it and click **Verify**. The hosting provider controls that address.

- Choose the import range. If the back catalog is already on YouTube, start after the latest existing episode. Each imported audio file becomes a static video with the show artwork.

![RSS feed → Email verification · Initial import → Private videos · Publish → Future episodes sync](./assets/diagram.svg)

- First imports are private. Review copyright and monetization in **Videos**, then publish from **Podcasts**. Check **Default RSS video visibility** for future uploads.

- Changing feed audio does not update an existing video. Under **Podcasts → Videos → ⋮ → Re-upload from RSS feed**, a new video is created and the old one becomes private with its statistics.

- To hide an episode still in the feed, set it private. Simply deleting the YouTube copy can trigger re-ingestion. Editing YouTube metadata leaves the source feed unchanged.
