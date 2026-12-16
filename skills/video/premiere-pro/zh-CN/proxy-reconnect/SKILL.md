---
name: premiere-pro-proxy-reconnect
title: "代理：创建、附加与重新连接全分辨率媒体"
description: "关联原片和代理，区分监视器代理切换与导出媒体来源设置。"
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

# 代理：创建、附加与重新连接全分辨率媒体

一个项目项可同时关联两份文件。代理帧大小影响解码负担，序列尺寸保持不变。

1. 在**项目**面板选中在线的原片，右键选**代理 > 创建代理**，帧大小选**一半**，预设选 **ProRes QuickTime 代理**，可选加图标水印。

2. 在**目标 > 选择位置**中按卡号分文件夹，点**确定**。Media Encoder 在后台生成副本并自动附加。

![一个剪辑关联两份文件](./assets/proxy-pair.svg)

3. 已有代理时右键选**代理 > 附加代理**，按文件名和媒体开始时间匹配。封装格式不同时取消扩展名匹配。帧率、时长与音频声道布局须一致。

4. 从**节目监视器 > 按钮编辑器（+）** 拖出**切换代理**。此按钮切换回放来源，可用代理水印辨认当前文件。

5. 原片离线时选**代理 > 重新连接全分辨率媒体**。从在线原片导出时，在**媒体文件 > 常规**关闭**使用代理**和**使用预览**。

![画面来自哪份文件？](./assets/export-source.svg)
