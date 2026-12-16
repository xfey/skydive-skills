---
name: final-cut-pro-library-storage
title: "资源库储存位置、整合与数据库备份"
description: "把外部媒体整合进资源库，区分缓存与备份。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["资源库属性", "整合", "缓存"]
sources:
  - title: "Apple · 设定储存位置"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver7db6ffe77/mac"
  - title: "Apple · 整合项目和资源库"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver9c7660349/mac"
  - title: "Apple · 恢复资源库"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver85d95b8a9/mac"
---

# 资源库储存位置、整合与数据库备份

修改储存位置会指定目标位置，已有的外部原始媒体仍可能指向旧磁盘。

1. 选择资源库并按 **⌃⌘J**，在“储存位置”下点按“修改设置”。将媒体设为“在资源库中”或指定媒体磁盘的文件夹。

2. 单独设置缓存，存放渲染、分析数据、缩略图和波形。将备份存到与工作资源库不同的宗卷。

![资源库属性，储存位置、媒体 · 原始文件、缓存 · 渲染文件、备份 · 数据库](./assets/diagram.svg)

3. 在“媒体”下点按“整合”。另一台机器需要现成的优化或代理媒体时再勾选对应选项。只带原始媒体也可稍后转码。

4. 在浏览器选中片段并按 **⇧⌘R**，在访达中显示实际文件。断开源磁盘前可用这个方法定位外部链接。

5. 用“文件 > 打开资源库 > 从备份”打开指定日期的数据库。自动备份含剪辑和元数据，媒体文件需另行备份。
