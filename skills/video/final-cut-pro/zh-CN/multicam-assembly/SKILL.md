---
name: final-cut-pro-multicam-assembly
title: "多机位角度编排与同步"
description: "按摄像机归组多段录制，使用时间码、标记或声音对齐角度。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["多机位片段", "摄像机角度", "角度同步"]
sources:
  - title: "Apple · 添加摄像机名称和角度"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver26f5c183/mac"
  - title: "Apple · 创建多机位片段"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver23c764f1/mac"
  - title: "Apple · 同步和调整摄像机角度"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver23c76b1a/mac"
---

# 多机位角度编排与同步

编排决定哪些文件共用一行，同步决定各行在时间上的位置。

1. 在浏览器中选择同一台摄像机的所有文件。在信息检查器中选能显示“摄像机角度”的元数据视图，统一填写角度。逐台设置。

2. 选中各路素材，选取“文件 > 新建 > 多机位片段”。点按“使用自定义设置”，把“角度编排”设为“摄像机角度”。

![对齐各行，保留录制间隔，机位 A、机位 B、录音机](./assets/diagram.svg)

3. 同一角度内连续走码的素材，将“角度片段排序”设为“时间码”。按内容创建日期排序需要各机时钟一致。

4. 在“角度同步”中，同步走码的素材选择“时间码”，用 **M** 标出共同提示的素材选择“角度上的第一个标记”。

5. 各机录有相同参考声时启用“将音频用于同步”。混用不同录制帧速率时，在视频设置中指定多机位帧速率。
