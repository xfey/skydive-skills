---
name: sketch-workspace-sharing
title: "工作区链接与交付权限"
description: "链接到文档、框架或精确画布位置，设置网页审阅与下载范围。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["工作区", "分享", "权限", "复制链接"]
sources:
  - title: "Sharing a document via link or email"
    url: "https://www.sketch.com/docs/sharing-and-collaborating/sharing-and-viewing-documents/sharing-a-document/"
  - title: "Managing share settings"
    url: "https://www.sketch.com/docs/sharing-and-collaborating/sharing-and-viewing-documents/managing-share-settings/"
  - title: "Export"
    url: "https://www.sketch.com/docs/developer-handoff/export/"
---

# 工作区链接与交付权限

工作区文档用工具栏 **Share → Copy Link**。也可在工作区窗口右键点缩略图选 **Copy Link**。

- 只选一个顶层框架按 **⇧⌘C** 复制该框架网址。先清空选择则复制当前页面链接。

- 若要保留缩放和平移位置，在网页画布定位后右键选 **Copy Link from Position**，记录当前文档视口。

![文档、框架和视口链接逐步缩小定位范围](./assets/workspace-sharing.svg)

- 在网页文档打开 **Share**。网页审阅用 **View**，参与修改设计用 **Edit**。单纯复制网址不会更改访问权限。

- 在 **Everyone (No Access)** 下，公开访问默认 **Cannot access the document**。工作区管理员也可完全禁用公开链接。

- 开发下载需启用 **Can download and inspect**。公开链接的评论另有权限。批量下载还需要预先标记可导出层或切片。
