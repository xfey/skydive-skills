---
name: premiere-pro-proxy-reconnect
title: "用代理剪 4K 素材并重新连接原片"
description: "批量生成轻量副本，按时间码附加机内代理，再回到全分辨率交付。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["代理", "收录", "ProRes", "离线剪辑", "Media Encoder"]
sources:
  - title: "在 Premiere 中创建代理 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/organize-media/ingest-proxy-workflow/create-proxies.html"
  - title: "在 Premiere 中将代理附加到全分辨率媒体 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/organize-media/ingest-proxy-workflow/attach-proxies-to-full-resolution-media.html"
  - title: "在 Premiere 中将全分辨率媒体重新连接到代理文件 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/organize-media/ingest-proxy-workflow/reconnect-full-resolution-media-to-proxies.html"
  - title: "在 Premiere 中导出代理 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/organize-media/ingest-proxy-workflow/export-proxies.html"
  - title: "How to Use Proxies to Edit Fast in Adobe Premiere Pro CC — Premiere Gal"
    url: "https://premieregal.com/blog/2018/7/18/how-to-use-proxies-to-edit-fast-in-adobe-premiere-pro-cc"
---

# 用代理剪 4K 素材并重新连接原片

以 3840 × 2160 的采访为例，半尺寸代理为 1920 × 1080，序列仍保留 UHD 尺寸。

1. 在**项目**面板选中在线的原片，右键选**代理 > 创建代理**，帧大小选**一半**，预设选 **ProRes QuickTime 代理**，加上图标水印。
2. 在**目标 > 选择位置**中按卡号分文件夹，点**确定**。Media Encoder 在后台生成副本并自动附加。

![一个剪辑关联两份文件](./assets/proxy-pair.svg)

3. 已有机内代理时，直接选原片，右键选**代理 > 附加代理**。按文件名和媒体开始时间匹配，MOV 配 MP4 时取消扩展名匹配，点**附加**指定首对文件。帧率、时长和音频声道布局须一致。
4. 在**节目监视器 > 按钮编辑器（+）**把**切换代理**拖到按钮栏。切换时对照同一帧场记板，水印应随之出现和消失。
5. 只有代理在线时，右键选**代理 > 重新连接全分辨率媒体**，指向原始卡目录。交付时在**媒体文件 > 常规**中关闭**使用代理**和**使用预览**。

![画面来自哪份文件？](./assets/export-source.svg)
