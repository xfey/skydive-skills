---
name: ableton-live-collect-files
title: "全部收集并保存与丢失文件定位"
description: "检查 Set 引用，重新定位丢失素材，把外部文件复制进可迁移的工程。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["全部收集并保存", "管理文件", "丢失的文件"]
sources:
  - title: "Ableton · Live 12 · 管理文件和 Set"
    url: "https://www.ableton.com/zh-cn/live-manual/12/managing-files-and-sets/#collecting-external-files"
  - title: "Ableton · Live 12 · 计算机音频资源与策略"
    url: "https://www.ableton.com/zh-cn/live-manual/12/computer-audio-resources-and-strategies/"
---

# 全部收集并保存与丢失文件定位

Live Set 可以引用工程以外的采样。收集操作会将引用的素材复制进工程文件夹。

1. 先将 Set 存入独立工程。打开【文件 > 管理文件 > 管理 Set > 查看文件】，展开条目查看引用它们的 Clip 或乐器。

2. 在【丢失的文件】点击【定位】。为【自动搜索】指定源文件夹并点击【执行】。遇到多个候选文件时先选择正确来源。

3. 在【外部文件】选择特定来源，点击【收集并保存】确认。要检查多个 Set，使用【管理工程】。

![工程迁移](./assets/diagram.svg)

4. 选择【文件 > 全部收集并保存】收集当前 Set 的外部引用。若目标电脑缺少相应内容，也要收集核心库和 Pack 文件。

5. 迁移整个工程文件夹。第三方插件仍需安装。若目标电脑缺少装置，可提前冻结依赖这些装置的轨道以供播放。
