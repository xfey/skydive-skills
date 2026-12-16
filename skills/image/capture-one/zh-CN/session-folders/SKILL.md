---
name: capture-one-session-folders
title: "会话文件夹与收藏夹"
description: "会话直接浏览磁盘文件夹，目录则能统一管理多个磁盘上的原片。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["会话", "收藏夹", "精选集", "库", "Session", "Favorites", "Selects", "Library"]
sources:
  - title: "Starting a tethered Session"
    url: "https://support.captureone.com/hc/en-us/articles/360002549817-Starting-a-tethered-Session"
  - title: "Folders in Sessions"
    url: "https://support.captureone.com/hc/en-us/articles/360002525898-Folders-in-Sessions"
  - title: "Session Favorites"
    url: "https://support.captureone.com/hc/en-us/articles/360002554838-Session-Favorites"
  - title: "Selecting the capture folder from a Favorite (Sessions)"
    url: "https://support.captureone.com/hc/en-us/articles/360002555058-Selecting-the-capture-folder-from-a-Favorite-Sessions"
  - title: "Capture One 16.8.4 release notes"
    url: "https://support.captureone.com/hc/zh-cn/articles/37579026875677-Capture-One-16-8-4-release-notes"
---

# 会话文件夹与收藏夹

会话直接浏览磁盘文件夹，目录则能统一管理多个磁盘上的原片。

1. 在**文件 > 新建会话**中指定名称和位置。迁移时一并移动 .cosessiondb 文件及四个工作文件夹。

2. 在**库 > 会话文件夹**中，Capture 接收联机照片。移到 Selects 会改变原片路径，只想归类可用相册。

![拍摄 (接收新文件) · 精选 (移动原片) · 输出 (导出的文件) · 废纸篓 (仅限本会话)](./assets/controls.svg)

3. Output 是默认导出位置。移除的文件在清空前保留在 Trash 中。这两处均不备份 Capture。

4. 点**会话收藏夹 > +** 为其他文件夹建立索引。右键将收藏夹中的文件夹设为拍摄文件夹，后续照片即写入该处。移除收藏项会保留磁盘文件。
