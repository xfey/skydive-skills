---
name: capcut-relink-moved-media
title: "Missing media and folder-based relinking"
description: "Reconnect missing media folder by folder and avoid confusing identically named camera files or proxies."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [Media lost, Link to media, relink, migration, offline]
sources:
  - title: "How to bulk correct Media Lost in CapCut for Desktop · Ben King"
    url: "https://www.youtube.com/watch?v=WdkUxhE5uPg"
  - title: "剪映专业版跨设备剪辑全攻略！工程文件备份与迁移技巧，教你无缝恢复草稿，换台电脑也能接着剪，再也不用担心素材丢失！ · 哼哼AI_您的AI朋友"
    url: "https://www.youtube.com/watch?v=tp4EFpxvdUw"
  - title: "【剪映专业版】一招解决剪映的媒体丢失问题！ · 后期老蒋"
    url: "https://www.youtube.com/watch?v=6Y-HmY7dGo0"
---

# Missing media and folder-based relinking

The same filename can refer to different clips in different folders. Match the original path and duration before allowing automatic relinking.

1. Bring the source folders alongside the project copy. In **Media** inspect a **Media lost** item’s old path, filename and duration. Reconnect the drive first if only its mount changed.

2. Right-click a missing item and choose **Link to media** or **Relink**. Select its original file in the matching source folder. Avoid using a proxy or encoded export as the replacement.

![Folder and duration disambiguate two same-named files](./assets/tracks.svg)

3. Allow automatic matching within the folder where available. For remaining items select missing files from the same directory together and repeat one folder at a time.

4. Check the first and last used frames for duplicate names. If the content is wrong, relink that item individually to correct its timeline references.
