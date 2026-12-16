---
name: obs-studio-browser-source
title: "Browser viewport, lifecycle and audio"
description: "Size a web page independently of its transform and control reloads, interaction and mixer audio."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Browser", "Custom CSS", "Control audio via OBS", "Interact"]
sources:
  - title: "Browser Source"
    url: "https://obsproject.com/kb/browser-source"
  - title: "OBS Studio · obs-browser · en-US"
    url: "https://github.com/obsproject/obs-browser/blob/master/data/locale/en-US.ini"
---

# Browser viewport, lifecycle and audio

The browser renders a web viewport into a source texture. Resizing the viewport can reflow the page, while transforming the item scales the rendered pixels.

1. Use + in `Sources` and choose `Browser`. Enter a `URL` or enable `Local file`. Set `Width` and `Height` in CSS pixels to match the page layout.

2. In `Custom CSS` try `body { margin: 0; background: transparent; }`. Opaque child elements still cover layers underneath.

3. `Shutdown source when not visible` unloads a hidden page and discards in-memory state. `Refresh browser when scene becomes active` reloads on activation. Leave both off for a persistent session.

![URL and CSS feed the browser viewport with separate interaction and audio paths](./assets/diagram.svg)

4. Right-click the source and choose `Interact` to send clicks, scrolling and typing to the page. Preview dragging moves the scene item.

5. Enable `Control audio via OBS` for a mixer channel with filters and track routing. Use `Use custom frame rate` to set a separate rendering cadence for the page.
