---
name: yt-studio-scheduled-live
title: "Scheduled encoder streams and webcam events"
description: "Choose a capture method and connect to the scheduled watch page."
app: youtube-studio
app_name: "YouTube Studio"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Live Control Room", "Stream key", "Webcam", "Encoder"]
sources:
  - title: "YouTube Help · Create a live stream with an encoder"
    url: "https://support.google.com/youtube/answer/2907883?hl=en"
  - title: "YouTube Help · Stream with a webcam"
    url: "https://support.google.com/youtube/answer/9227509?hl=en"
  - title: "YouTube Help · Manage live stream settings"
    url: "https://support.google.com/youtube/answer/9854503?hl=en"
---

# Scheduled encoder streams and webcam events

**Create → Go live → Live Control Room → Manage → Schedule stream**

- Enable live streaming ahead of the event. First activation can take up to 24 hours. For a browser camera choose **Webcam**, allow camera and microphone access and select devices.

- For an external encoder choose **Stream** or schedule through **Manage**. Enter title, audience, visibility, date and time. Share the resulting watch URL with viewers.

- Reopen the scheduled event under **Manage**. Copy **Stream URL** and **Stream key** from its stream settings into the corresponding encoder fields. Keep the key private.

![Webcam → Browser capture · Encoder → Stream URL + key · Manage → Reopen event](./assets/diagram.svg)

- For reuse choose **Select stream key → Create new stream key**. Only an owner or manager can click **Reset** next to the hidden key. Update every encoder that used the previous key.

- Send the feed and inspect the event preview and stream health. With auto-start off, click **Go live** when ready. The scheduled time alone supplies no video signal.

- For webcam events confirm the preview and microphone before going live. End the broadcast with **End stream** and then stop any external encoder.
