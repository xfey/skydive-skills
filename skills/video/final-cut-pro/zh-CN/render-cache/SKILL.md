---
name: final-cut-pro-render-cache
title: "后台渲染与生成文件清理"
description: "按需渲染复杂区段，按范围回收缓存空间。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["渲染所选部分", "后台任务", "缓存"]
sources:
  - title: "Apple · 后台渲染"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver717f3ca3/mac"
  - title: "Apple · 管理渲染文件"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver68a8c250/mac"
  - title: "Apple · 查看后台任务"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver64e71609/mac"
  - title: "Apple · 播放设置"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verb8e60ab7/mac"
---

# 后台渲染与生成文件清理

渲染文件缓存时间线处理结果，转码文件对应源片段，两类文件分别控制删除。

1. 选取“Final Cut Pro > 设置 > 播放”（**⌘,**），调节后台渲染与空闲延时。频繁修改期间可关闭，减少重复渲染。

2. 选择片段按 **⌃R** 渲染所选部分，按 **⌃⇧R** 渲染全部待处理区域。后续修改会使受影响的缓存帧失效。

![生成的资源库文件，渲染文件、未使用、全部、优化媒体、代理媒体](./assets/diagram.svg)

3. 按 **⌘9** 展开渲染任务，分别查看渲染、转码与共享进度。

4. 选择资源库并用“文件 > 删除生成的资源库文件”。只勾选“删除渲染文件”。未使用选项保留现用缓存，全部选项清空后可重新生成。保留代理和优化媒体时不勾对应选项。
