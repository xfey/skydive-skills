---
name: davinci-resolve-paste-attributes-timing
title: "粘贴属性与不同片长的关键帧时序"
description: "向多个片段传递指定检查器参数，保留原动画时序或按目标时长缩放。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["粘贴属性", "保持时序", "拉伸以适配", "波纹"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 1014–1016"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=1014"
---

# 粘贴属性与不同片长的关键帧时序

粘贴属性复制当前设置。完成后各目标片段均可独立编辑。

1. 按 **Shift+4** 到剪辑页，选源片段按 **Cmd+C**（Windows **Ctrl+C**）。多选目标片段按 **Option+V**（Windows **Alt+V**）或选 `编辑 > 粘贴属性`。

2. 只勾选需要的视频或音频属性。仅复制插件时取消勾选变换，保留各片段原有构图。

3. 在关键帧选项选保持时序（Maintain Timing），保留原始间隔。12 帧的过渡仍为 12 帧。后面的关键帧可能落在较短目标之外。

![较长目标片段上保留与拉伸关键帧间距的区别](./assets/diagram.svg)

4. 拉伸以适配（Stretch to Fit）按目标长度缩放关键帧间隔。目标片长加倍，帧间时间约加倍。

5. 复制变速效果时可启用波纹序列，使后续剪辑随时长变化而移动。点击 `应用`，在关键帧面板查看端点位置。
