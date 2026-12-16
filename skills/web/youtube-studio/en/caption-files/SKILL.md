---
name: yt-studio-caption-files
title: "Timed subtitle uploads and file formats"
description: "Import timed SRT or WebVTT cues without realigning them to the spoken language."
app: youtube-studio
app_name: "YouTube Studio"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Subtitles", "SRT", "VTT", "Upload file"]
sources:
  - title: "YouTube Help · Add subtitles & captions"
    url: "https://support.google.com/youtube/answer/2734796?hl=en"
  - title: "YouTube Help · Supported subtitle and closed caption files"
    url: "https://support.google.com/youtube/answer/2734698?hl=en"
---

# Timed subtitle uploads and file formats

**Subtitles → video → Add language → Subtitles → Add**

- Choose the language **of the text**. Reuse its existing row if present. In layouts grouping translations under **Languages**, open that video's subtitles column.

- Choose **Upload file → With timing → Continue** for existing cue times. Use **Without timing** only for a transcript that still needs alignment.

- For basic `.srt`, save plain UTF-8, number each cue and use `00:00:01,250 --> 00:00:03,500`. Separate cues with blank lines. Styling may be lost.

![SRT → 00:00:01,250 · VTT → 00:00:01.250 · With timing → Preserve cues](./assets/diagram.svg)

- For `.vtt`, keep the `WEBVTT` header, blank line and period-based milliseconds. Changing an SRT file extension alone leaves incompatible syntax.

- Choose the file and **Save**. Preview cues near the beginning and end. A consistent offset suggests a different start, increasing drift suggests a different cut or timebase.

- Correct timings in the editor and **Publish** if the track remains a draft. A timed translation can use different words while retaining the original cue boundaries.
