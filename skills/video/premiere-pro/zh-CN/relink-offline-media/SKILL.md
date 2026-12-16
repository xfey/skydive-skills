---
name: premiere-pro-relink-offline-media
title: "按原卡路径找回多机位同名离线素材"
description: "结合最后路径和起始时间码，分卡重链离线文件，避免同名镜头串接。"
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

# 按原卡路径找回多机位同名离线素材

两台相机都有 C001.mov，仅按文件名搜索可能把等长的全景接成特写。

1. 在**项目**面板只选一张卡的离线项，右键选**链接媒体**。先看**最后路径**中的机位与卡号，例如 CAM_B/03。
2. 在**匹配文件属性**保留**文件名**和**扩展名**。起始时间码不同时加上**媒体开始时间**，卷号不同则加上**磁带名称**。

![同名文件先比路径](./assets/match.svg)

3. 重名时先关掉自动重新链接，启用**使用媒体浏览器查找文件**。点**定位**，进入 CAM_B/03 后在该目录**搜索**。
4. 选候选文件，对照首帧的场记板和预计时长。确认后再批量重链该卡上能唯一匹配的其余文件。
5. 停在已修复的镜头上，定位对应视频轨，按 **F** 匹配帧。若当前只有代理在线，用**代理 > 重新连接全分辨率媒体**指定原片。

![限定到单卡搜索](./assets/locate.svg)
