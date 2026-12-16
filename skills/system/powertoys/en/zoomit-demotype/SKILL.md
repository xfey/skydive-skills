---
name: powertoys-zoomit-demotype
title: "Drive ZoomIt DemoType from a text file"
description: "Set playback speed and move between prepared text snippets during live typing."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["ZoomIt", "DemoType", "Typing speed"]
sources:
  - title: "ZoomIt · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/zoomit"
  - title: "ZoomIt shortcuts · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/sysinternals/downloads/zoomit"
  - title: "ZoomIt DemoType · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/settings-ui/Settings.UI/Strings/en-us/Resources.resw"
---

# Drive ZoomIt DemoType from a text file

Set playback speed and move between prepared text snippets during live typing.

1. Open **PowerToys Settings > ZoomIt > DemoType > Input file** and choose a text file. Separate snippets with `[end]`. Insert a two-second pause with `[pause:2]` or a Return keystroke with `[enter]`.

2. For automatic typing set **DemoType typing speed** between 10 and 100. Larger numbers type faster. The default is 55.

3. Focus the intended insertion point and press **Ctrl+7**. DemoType sends text to the active app, so changing focus changes the recipient.

![Input file — Text snippets → Start — Ctrl + 7 → Previous — Ctrl + Shift + 7](./assets/diagram.svg)

4. Enable **Drive input while typing** for manual pacing. Type to advance the prepared input and press **Space** at the end of a snippet to release keyboard control.

5. Use **Ctrl+Shift+7** to return to the preceding snippet. After the final snippet, the file reloads from the beginning.
