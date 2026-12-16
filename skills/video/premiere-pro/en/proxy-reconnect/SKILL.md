---
name: premiere-pro-proxy-reconnect
title: "Proxies: Creation, Attachment and Full-Resolution Reconnection"
description: "Pair originals with editorial proxies and distinguish the monitor toggle from export source settings."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["proxy", "ingest", "ProRes", "offline editing", "Media Encoder"]
sources:
  - title: "Create proxies in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/organize-media/ingest-proxy-workflow/create-proxies.html"
  - title: "Attach proxies to full-resolution media in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/organize-media/ingest-proxy-workflow/attach-proxies-to-full-resolution-media.html"
  - title: "Reconnect full-resolution media to proxies in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/organize-media/ingest-proxy-workflow/reconnect-full-resolution-media-to-proxies.html"
  - title: "Export proxies in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/organize-media/ingest-proxy-workflow/export-proxies.html"
  - title: "How to Use Proxies to Edit Fast in Adobe Premiere Pro CC — Premiere Gal"
    url: "https://premieregal.com/blog/2018/7/18/how-to-use-proxies-to-edit-fast-in-adobe-premiere-pro-cc"
---

# Proxies: Creation, Attachment and Full-Resolution Reconnection

A single Project item can reference both files. Proxy frame size changes decoding load while sequence dimensions stay fixed.

1. Select online clips in **Project**. Right-click **Proxy > Create Proxies**, choose **Half** and **ProRes QuickTime Proxy**, and optionally add an icon watermark.

2. Under **Destination > Choose Location**, use a separate folder per camera card. Click **OK**. Media Encoder creates and attaches the copies in the background.

![One clip, two linked files](./assets/proxy-pair.svg)

3. For existing files right-click **Proxy > Attach Proxies**. Match name and media start. Clear extension matching for different containers. Frame rate, duration and audio channel layout must agree.

4. Drag **Toggle Proxies** from **Program Monitor > Button Editor (+)** to the toolbar. The button switches playback sources. A proxy watermark makes the active source visible.

5. Use **Proxy > Reconnect Full Resolution Media** to restore missing originals. For export from online originals leave **Media File > General > Use Proxies** and **Use Previews** off.

![Which file supplies the frame?](./assets/export-source.svg)
