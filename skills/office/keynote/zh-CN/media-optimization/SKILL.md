---
name: keynote-media-optimization
title: "ProRes、HEVC 与 HEIC 的导入优化设置"
description: "控制新导入媒体的自动转换，区分导入优化与已有媒体的压缩。"
app: keynote
app_name: "Apple Keynote"
app_version: "15+"
category: office
lang: zh-CN
os: [macos]
tags: ["添加媒体", "为较旧设备优化媒体", "HEVC", "HEIC", "ProRes"]
sources:
  - title: "在 Mac 上的 Keynote 演示文稿中设定影片和图像格式 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/tan12af068f9/mac"
  - title: "在 Mac 上的 Keynote 讲演中缩小演示文稿文件大小 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/tand16e52f8w/16.0/mac/1.0"
---

# ProRes、HEVC 与 HEIC 的导入优化设置

控制新导入媒体的自动转换，区分导入优化与已有媒体的压缩。

1. 插入文件前打开`Keynote 讲演 > 设置 > 通用 > 添加媒体`。偏好设置仅影响之后新添加的媒体。

2. 取消勾选两项优化可保留原始编码和图像格式。接收设备需支持原格式才能正常播放。

3. 只勾选**为 iPhone、iPad 和 Apple Vision Pro 优化媒体**可保留 HEVC 与 HEIC，并将 ProRes 转为 HEVC，设备不支持时转为 H.264。

![两项均关闭（保留原格式），移动设备（ProRes 转 HEVC），较旧设备（H.264 与 SDR）](./assets/diagram.svg)

4. 只勾选**为较旧设备优化媒体**，将 HEVC 和 ProRes 转为 H.264，HEIC 转为兼容图像，HDR 变为 SDR。两项都勾选还会转换其他不受支持的格式。

5. 对已插入文稿的片段用`文件 > 缩小文件大小`。H.264 会将透明区域变黑，带 Alpha 通道的叠加素材宜保留原格式。
