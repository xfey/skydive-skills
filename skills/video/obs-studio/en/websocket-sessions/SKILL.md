---
name: obs-studio-websocket-sessions
title: "WebSocket server and client sessions"
description: "Connect a remote controller and distinguish server availability from an identified session."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["WebSocket Server Settings", "Enable Authentication", "Connected WebSocket Sessions"]
sources:
  - title: "Remote Control Guide"
    url: "https://obsproject.com/kb/remote-control-guide"
  - title: "OBS Studio · obs-websocket · en-US"
    url: "https://github.com/obsproject/obs-websocket/blob/master/data/locale/en-US.ini"
---

# WebSocket server and client sessions

OBS includes a WebSocket 5.x server. A controller connects to the computer running OBS and authenticates before sending scene or output commands.

1. Open `Tools > WebSocket Server Settings` and select `Enable WebSocket server`. Set `Server Port`, normally **4455**, then `Apply`.

2. Leave `Enable Authentication` enabled. Use `Generate Password` to replace the secret. Update the stored `Server Password` on each controller after changing it.

3. Open `Show Connect Info`. For a local client use 127.0.0.1. For another device choose the OBS host address on the shared network. Check `Server IP (Best Guess)` on machines with several adapters.

![Server port and password lead to an identified WebSocket session](./assets/diagram.svg)

4. Inspect `Connected WebSocket Sessions`. Match `Remote Address` and `Identified`, then watch `Messages In/Out` while changing scenes to distinguish an idle client from an unconnected one.

5. `Kick` disconnects one session. Disable the server to stop new connections. Safe Mode leaves WebSockets disabled.
