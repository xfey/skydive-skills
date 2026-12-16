---
name: audition-punch-roll
title: "Punch and Roll, pre-roll and replacement takes"
description: "Set a repeatable recording entry with a lead-in or confine a replacement take to a selected interval."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Punch and Roll", "Pre-roll", "Punch Again"]
sources:
  - title: "Record and edit audio files with Adobe Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/importing-recording-and-playing/recording-audio.html"
  - title: "Using the visual keyboard shortcuts and customizing shortcuts | Audition"
    url: "https://helpx.adobe.com/audition/desktop/workspace-and-setup/finding-customizing-shortcuts.html"
  - title: "Import & work with video clips in Adobe Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/video-and-surround-sound/importing-video-video-clips.html"
---

# Punch and Roll, pre-roll and replacement takes

Punch and Roll cues playback before one entry point. A range punch also fixes the exit.

1. In Multitrack choose the track **Input**, enable **Arm For Record** and set monitoring. Right-click **Record** and select **Punch and Roll Mode** or press **⌥⇧Space** (Alt+Shift+Space).

2. Under **Playback and Recording** in Audition Settings (Windows Preferences), set **Pre-roll**. The default is five seconds.

![Pre-roll · Playback · 5 s · Punch in · Recording starts · Takes · Same start point](./assets/diagram.svg)

3. Position the playhead at the desired entry and click **Record**. Playback starts earlier and switches to recording at the cue. The Video panel can display the countdown.

4. Assign **Punch Again** in `Edit > Keyboard Shortcuts` to stop the current pass and restart from the previous punch point with pre-roll.

5. For a bounded punch, return to normal recording, select a time range on the armed track and start before it. Playback resumes after the range. Repeated takes stack on the track.
