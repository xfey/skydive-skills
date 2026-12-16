---
name: yt-studio-moderation-rules
title: "Moderation levels, blocked terms and user lists"
description: "Set channel defaults and distinguish reviewable messages from hidden users."
app: youtube-studio
app_name: "YouTube Studio"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Blocked words", "Hidden users", "Block links", "Approved users"]
sources:
  - title: "YouTube Help · Learn about comment settings"
    url: "https://support.google.com/youtube/answer/4409780?hl=en"
  - title: "YouTube Help · Change comment settings"
    url: "https://support.google.com/youtube/answer/9482556?hl=en"
  - title: "YouTube Help · Comment moderation"
    url: "https://support.google.com/youtube/answer/9483359?hl=en"
---

# Moderation levels, blocked terms and user lists

**Settings → Community moderation → Content controls**

- Under video comments choose **On → None, Basic, Strict** or **Hold all**. Basic holds likely inappropriate comments. Strict holds a wider range of comments. Hold all requires approval for every comment.

- Defaults govern new uploads. For existing videos use **Content → select rows → Edit → Comments**. **Pause** keeps old comments visible. **Off** hides them until re-enabled.

- Enter comma-separated **Blocked words** and enable link blocking. Matching comments and URLs can go to **Community → Comments → Held** for up to 60 days. Matching live messages are blocked.

![Basic · Strict → Hold likely abuse · Blocked words → Review matches · Hidden users → Outside queue](./assets/diagram.svg)

- Under **User management**, add the correct channel to **Approved users** to bypass applicable filters. This grants no Studio editing access.

- Add a channel URL to **Hidden users** or hide from a comment menu. Its comments disappear across the channel, including from Studio review. Click **Save**.

- Word, link and hidden-user rules apply channel-wide. For a single upload adjust **Show more → Comments and ratings** instead. Made-for-kids videos have comments disabled.
