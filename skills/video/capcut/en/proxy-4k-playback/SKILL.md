---
name: capcut-proxy-4k-playback
title: "Proxy editing and 4K preview performance"
description: "Separate source decoding from effects load, reduce preview cost and return to originals for detail work."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [proxy, Performance, 4K, playback, hardware decoding]
sources:
  - title: "How to Use Proxies in CapCut PC - Better Performance and Smooth Editing - Lesson 80 CapCut Tutorial · Edit in Minutes - Quick Tutorials"
    url: "https://www.youtube.com/watch?v=UIzwFChWvt8"
  - title: "剪映电脑版 - 如何解决剪映剪辑过程中的卡顿现象 : 代理模式／清除缓存文件／使用新建复合片段 · 桃李芬芳"
    url: "https://www.youtube.com/watch?v=LY5WblG1TL8"
  - title: "【剪映百问百答】监视器模糊和代理模式 · 老张爱叨叨"
    url: "https://www.youtube.com/watch?v=h__jngboi9E"
  - title: "How Do I Export 2K/4K Videos in CapCut?"
    url: "https://www.capcut.com/help/export-videos-in-capcut"
---

# Proxy editing and 4K preview performance

Proxies reduce source decoding load. Preview quality affects playback resolution. Compare an untreated clip with the same interval under effects to isolate processing bottlenecks.

1. Open the gear menu `Settings > Performance`. Enable **Proxy** and choose **720p** if offered. Use a fast local proxy location with free space. Some versions expose Proxy in project settings.

2. Wait for proxy generation for the imported clips. Set the player **Preview quality** to a lower level during rough cuts. Test hardware decoding separately where available.

![Low-resolution preview and full-resolution output from the same source](./assets/comparison.svg)

3. If the bare clip runs smoothly, hide heavy effects tracks one at a time. Leave motion blur or noise reduction disabled while trimming, then restore them for finishing.

4. For fine masks and sharpness, disable proxy playback and restore full preview. Keep originals linked. Choose **4K** separately in **Export** and test a short section at delivery resolution.
