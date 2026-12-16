---
name: unreal-engine-sequence-shots
title: "主序列、镜头与子序列分层"
description: "把镜头剪辑与同时播放的动画或特效时间轴分开。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["影视", "Shots Track", "Master Sequence", "Subsequences", "Takes"]
sources:
  - title: "Epic Games · 虚幻引擎中的序列、镜头和镜头试拍"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/sequences-shots-and-takes-in-unreal-engine?application_version=5.5"
  - title: "Epic Games · 虚幻引擎中的过场动画子序列轨道"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/cinematic-subscequences-track-in-unreal-engine?application_version=5.6"
---

# 主序列、镜头与子序列分层

**Sequencer → +轨道 → 镜头轨道**

把镜头剪辑与同时播放的动画或特效时间轴分开。

- 含镜头轨道的关卡序列可作为主序列。把已有序列拖到该行，或用**+镜头**添加分段。

- 拖动分段主体改变位置，修剪两端调整使用的源范围。双击在上下文中编辑子序列。

- 较高行的重叠镜头优先。需要多个层同时求值时使用**子序列轨道**。

![镜头 / 时间剪辑 · 子序列 / 同时分层 · 试拍 / 多个版本](./assets/controls.svg)

- 打开分段**属性**。起始帧偏移跳过源帧。时间缩放2表示父序列每秒推进子序列两秒。

- 右键镜头 → **新建镜头试拍（New Take）**创建独立序列副本。通过镜头菜单切换试拍。普通引用若共用资产则同步更改。
