---
name: premiere-pro-relink-offline-media
title: "链接媒体：路径搜索、属性匹配与自动重链"
description: "按时间码、卷名和文件夹范围区分重名离线文件。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["链接媒体", "离线", "时间码", "媒体浏览器"]
sources:
  - title: "在 Premiere 中链接离线文件 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/organize-media/file-organization/locate-and-link-offline-files.html"
  - title: "手动查找并重新链接离线媒体 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/organize-media/file-organization/manually-locate-and-relink-offline-media.html"
  - title: "在 Premiere 中将全分辨率媒体重新连接到代理文件 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/organize-media/ingest-proxy-workflow/reconnect-full-resolution-media-to-proxies.html"
---

# 链接媒体：路径搜索、属性匹配与自动重链

**链接媒体**更改项目项指向的文件，引用该项目项的所有剪辑都跟随新路径。

1. 在**项目**面板选离线项，右键选**链接媒体**。通过**最后路径**按原文件夹或卡号分组。

2. 在**匹配文件属性**保留**文件名**和**扩展名**。起始时间码不同时加上**媒体开始时间**，卷号不同则加上**磁带名称**。

![同名文件先比路径](./assets/match.svg)

3. 重名时关闭**自动重新链接其他文件**，启用**使用媒体浏览器查找文件**，点**定位**，在对应目录内**搜索**。

4. 确认匹配前比较首帧与时长。其余文件匹配属性唯一且相对目录结构不变时，可自动重链。

5. 停在已修复的镜头上，定位对应视频轨，按 **F** 匹配帧。若当前只有代理在线，用**代理 > 重新连接全分辨率媒体**指定原片。

![限定到单卡搜索](./assets/locate.svg)
