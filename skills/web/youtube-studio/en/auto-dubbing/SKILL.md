---
name: yt-studio-auto-dubbing
title: "Automatic dubbing and review before release"
description: "Control generated language tracks and withhold individual dubs pending review."
app: youtube-studio
app_name: "YouTube Studio"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Languages", "Allow dubbing", "Review", "Publish"]
sources:
  - title: "YouTube Help · Use automatic dubbing"
    url: "https://support.google.com/youtube/answer/15569972?hl=en"
  - title: "YouTube Help · Change video language"
    url: "https://support.google.com/youtube/answer/6304325?hl=en"
---

# Automatic dubbing and review before release

**Settings → Channel → Advanced settings → Automatic dubbing**

- On eligible channels enable **Allow automatic dubbing**. Check the video language under **Content → video → Show more** so the source is interpreted correctly.

- Select **Manually review dubs before publishing**. Where offered, choose all languages or only experimental ones, then save.

- Open **Languages → video** and locate the generated dub for a target language. Use its preview to check names, idioms, numbers and synchronization.

![Allow dubbing → Channel default · Review → Listen by language · Publish → Release one dub](./assets/diagram.svg)

- Publish an approved version from that row. **Unpublish** hides a dub and permits later republication. Deletion removes the track.

- Automatic dubs cannot be edited line by line. To replace one, delete it and use **Dub → Add → Select file** to upload a complete audio recording.

- Unsupported source languages, limited speech, fast delivery or a Content ID claim can prevent generation. Captions remain a separate setting.
