---
name: pages-reduce-file-size
title: "缩小文件大小与媒体转换"
description: "在副本中兼顾图像分辨率、影片兼容性和修剪可恢复性。"
app: pages
app_name: "Apple Pages"
app_version: "15+"
category: office
lang: zh-CN
os: [macos]
tags: ["缩小文件大小", "HEVC", "H.264", "缩小副本"]
sources:
  - title: "在 Mac 上的 Pages 文稿中缩小文稿文件大小 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/pages/tan0a3e805bf/14.3/mac/1.0"
  - title: "在 Mac 上的 Pages 文稿中编辑视频和音频 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/pages/tan5c3a11718/mac"
---

# 缩小文件大小与媒体转换

在副本中兼顾图像分辨率、影片兼容性和修剪可恢复性。

1. 选取`文件 > 缩小文件大小`。缩小图像会按页面使用的分辨率处理。原图大而版面尺寸小时更节省空间，日后放大可用的细节也会减少。

2. “移除影片和音频已修剪的部分”会丢弃当前修剪控制柄之外的片段，此后无法把播放区间重新延伸到被丢弃的部分。

3. 选“兼容性最好 (H.264)”可提高播放兼容性，受支持系统可用“高效 (HEVC)”减小文件。后者要求硬件编码支持。

![图像（版面所需分辨率），影片（兼容性优先），高效编码（更高压缩率）](./assets/diagram.svg)

4. “保留原始格式”沿用原影片编码。“影片质量”限制最高分辨率，较小的影片不会放大。某些转换组合反而会增大文件。

5. “缩小副本”会将更改另存到新命名的文稿。“缩小此文件”则直接处理当前文稿。
