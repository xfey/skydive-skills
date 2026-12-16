---
name: powertoys-paste-files
title: "Create files and transcode media with Advanced Paste"
description: "Choose output actions by clipboard type and paste into a folder."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Advanced Paste", "Paste as file", "Transcode"]
sources:
  - title: "Advanced Paste · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/advanced-paste"
---

# Create files and transcode media with Advanced Paste

Choose output actions by clipboard type and paste into a folder.

1. Enable **PowerToys Settings > Advanced Paste > Actions > Paste as file**. Copy content and focus an Explorer folder that accepts file drops.

2. Press **Win+Shift+V**. Choose **Paste as .txt file** for text or **Paste as .html file** for browser data containing links and formatting.

3. For a clipboard bitmap choose **Paste as .png file**. The action generates a filename. **Image to text** instead recognizes characters for insertion into a text field.

![Text — TXT · HTML → Bitmap — PNG → Media — MP3 · MP4](./assets/diagram.svg)

4. Turn on **Transcode audio / video** and copy a media file. MP3 extracts audio from audio or video. MP4 encodes video as H.264 with AAC sound when present.

5. Assign separate MP3 and MP4 shortcuts under **Actions**. Focus the destination folder before invoking one so the resulting file has a paste target.
