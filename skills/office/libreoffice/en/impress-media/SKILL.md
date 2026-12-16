---
name: libreoffice-impress-media
title: "Linked and embedded media"
description: "Control playback and account for file dependencies when moving a presentation."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Impress", "Audio", "Video", "Media Player"]
sources:
  - title: "Audio or Video"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/moviesound.html"
  - title: "Media Player"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/mediaplayer.html"
---

# Linked and embedded media

Choose `Insert > Audio or Video` on the target slide. Select a file supported by the system’s media backend.

1. Enable **Link** to reference the original file. Leave it clear to embed the media where the file format permits.

2. Select the media object to reveal playback, position, volume and repeat controls. Drag its handles to set the video area.

![Link · Embed · Playback](./assets/impress-media.svg)

3. Use `Tools > Media Player` to preview the file separately. The slide show starts media on entering its slide and stops it on leaving.

4. Moving a linked presentation requires the media paths to remain accessible. Embedded files still require a compatible decoder.
