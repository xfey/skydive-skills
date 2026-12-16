---
name: premiere-pro-proxy-reconnect
title: "Cut with proxies and reconnect camera originals"
description: "Make lightweight editorial copies, attach camera proxies by timecode, and switch back to full resolution for delivery."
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

# Cut with proxies and reconnect camera originals

For a 3840 × 2160 interview, half-size proxies keep the framing at 1920 × 1080 while the sequence stays UHD.

1. Select online clips in **Project**. Right-click **Proxy > Create Proxies**, choose **Half** and **ProRes QuickTime Proxy**, then add an icon watermark.
2. Under **Destination > Choose Location**, use a separate folder per camera card. Click **OK**. Media Encoder creates and attaches the copies in the background.

![One clip, two linked files](./assets/proxy-pair.svg)

3. Already have proxies? Select originals and choose **Proxy > Attach Proxies** instead. Match name and media start, clear extension matching for MOV versus MP4, then **Attach** one pair. Frame rate, duration and audio channel layout must agree.
4. In **Program Monitor > Button Editor (+)** drag **Toggle Proxies** into the bar. Compare the same slate frame with and without the watermark.
5. If only copies are online, right-click **Proxy > Reconnect Full Resolution Media** and point to the camera card. For final export leave **Media File > General > Use Proxies** and **Use Previews** off.

![Which file supplies the frame?](./assets/export-source.svg)
