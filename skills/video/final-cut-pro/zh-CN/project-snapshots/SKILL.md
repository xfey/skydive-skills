---
name: final-cut-pro-project-snapshots
title: "项目快照与独立版本"
description: "决定复合片段或多机位片段后续的修改是否影响项目副本。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["快照", "项目设置", "多机位"]
sources:
  - title: "Apple · 复制项目和片段"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verfd45ffa45/mac"
  - title: "Apple · 修改项目的设置"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver4353c0d3/mac"
  - title: "Apple · 创建项目的正方形或竖屏版本"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver8bad7adc6/mac"
---

# 项目快照与独立版本

快照内嵌项目所引用的父片段副本，仍共用源媒体。

1. 在浏览器中选择项目。按 **⌘D** 复制，副本继续引用相同的父片段。

2. 打开共享的复合片段并编辑内容。引用该父片段的所有实例都会同步更新，普通项目副本中的实例也一样。

![父片段引用，原项目、普通副本、快照、共用父片段、内嵌副本](./assets/diagram.svg)

3. 修改父片段前，选取“编辑 > 拍摄项目的快照”（**⇧⌘D**）。给生成的项目重新命名，标明保留的是哪一版父片段。

4. 要生成其他格式，选取“编辑 > 将项目复制为”，设定新的帧大小。宽高比改变时可使用“智能符合”重新构图。

5. 按 **⌘J** 查看项目属性。在添加素材前设定帧速率。已有剪辑需改帧速率时，新建目标帧速率的项目并粘贴序列。
