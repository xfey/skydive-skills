---
name: davinci-resolve-proxy-smart-cache
title: "代理媒体、智能渲染缓存与原片交付"
description: "剪辑时用轻量代理，调色时缓存高负载效果，精修交付前切回摄影机原片。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: [代理媒体, 智能缓存, DNxHR, 播放优化]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 18 剪辑师指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-18-Editors-Guide.pdf"
  - title: "Blackmagic Design · DaVinci Resolve 18 调色师指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-18-Colorist-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 8 · Proxies and Render Cache"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
  - title: "马泽法尔 · 用户定义与智能缓存"
    url: "https://www.youtube.com/watch?v=lAGsT8sBMgk"
  - title: "影视飓风 · 代理文件的生成"
    url: "https://www.youtube.com/watch?v=XZoXtVC7S1I"
---

# 代理媒体、智能渲染缓存与原片交付

代理媒体可跨时间线减轻源素材解码负担。渲染缓存保存当前剪辑中特定处理阶段的结果。

1. 按 **Shift+9** 到 `主设置 > 优化媒体和渲染缓存`。UHD 素材的 `代理媒体的分辨率` 选 `四分之一`，`代理媒体的格式` 选 `DNxHR LB`。在 `工作文件夹` 中将代理和缓存位置设到高速盘。
2. 右键点击 `媒体池` 所选片段 → `生成代理媒体`。选 `播放 > 代理的处理方式 > 优先使用代理文件`。3840 × 2160 素材在列表的 `代理` 列应显示 **960 × 540**。

![一份四分之一分辨率代理供两条时间线使用](./assets/decode.svg)

3. 精细抠像前切到 `禁用所有代理`。选 `播放 > 渲染缓存 > 智能` 处理高负载特效。播放或空闲时红条逐渐变蓝。更改缓存点上游的处理会使缓存条重新变红。
4. 某段卡顿却没有缓存条时，右键选 `渲染缓存调色输出`。全质量检查时选 `渲染缓存 > 无`，并关闭 `可用时使用优化媒体`。
5. 在 `交付` 页取消勾选 `使用代理媒体`、`使用优化媒体` 和 `使用渲染缓存图像`，从原片渲染。用 `播放 > 删除渲染缓存 > 未使用的` 清理旧缓存。

![只重建发生变化区间的缓存帧](./assets/cache.svg)
