---
name: reaper-project-bay
title: "工程资源池引用与目录清理"
description: "区分编排区实例、保留的媒体源与当前工程未引用的磁盘文件。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["工程资源池", "源媒体", "保留", "清理目录"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 221"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=221"
  - title: "REAPER Videos · Cleaning Up & Deleting Unused Files"
    url: "https://www.reaper.fm/videos.php#93PmxVjqZBI"
  - title: "Cockos · REAPER User Guide 7.86 · p. 453"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=453"
---

# 工程资源池引用与目录清理

1. 打开 `View > Project Media/FX Bay`，在资源池选择器中选当前工程。`Source Media` 列源媒体，`Media Items` 列使用这些源的实例。

2. 用筛选与试听控件定位文件。同一源可对应多个经过修剪的对象。删除一个对象后可能仍有其他引用。

3. 给源勾选 `Retain`，删除最后一个实例后仍保留资源池条目。拖回编排区即可复用。保留条目不会备份文件。

![三个不同范围](./assets/diagram.svg)

4. 要打包副本，选 `File > Save project as…`，建立工程子目录并勾选 `Copy all media into project directory`。查看复制后的源路径。

5. `File > Clean current project directory…` 根据当前工程列出清理候选。同目录的其他版本、子工程或其他工程仍可能引用这些文件。

6. 查看目录，只选确认废弃的文件。若有废纸篓或回收站选项，先选用它再点 `Remove selected files`。此操作会移除磁盘文件。
