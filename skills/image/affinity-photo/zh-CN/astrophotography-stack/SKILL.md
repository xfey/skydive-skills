---
name: affinity-photo-astrophotography-stack
title: "天文摄影帧校准与移除背景"
description: "按拍摄时段组织亮场和校准帧，剔除异常值并减去取样的天空渐变。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["天文摄影", "校准帧", "文件", "Sigma 剪切", "移除背景"]
sources:
  - title: "Affinity Photo 2 · 关于天文摄影堆叠"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Astrophotography/astro_about.html"
  - title: "Affinity Photo 2 · 创建一个天文摄影堆叠"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Astrophotography/astro_creating.html"
  - title: "Affinity Photo 2 · 堆叠选项面板（仅适用于天文摄影堆叠角色）"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Astrophotography/astro_panelStackingOptions.html"
  - title: "Affinity Photo 2 · 移除背景"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Filters/filter_removeBackground.html"
---

# 天文摄影帧校准与移除背景

按拍摄时段组织亮场和校准帧，剔除异常值并减去取样的天空渐变。

1. 选择 **文件 > 新建天文摄影堆叠**。在 **文件** 面板每次 **添加文件** 前指定 **类型**，先载入亮场帧（帮助中称“高亮边框”）。每次拍摄单独建立文件组以匹配校准帧。

2. 暗场（深色边框）记录热信号与热像素，平场（平面边框）记录照度不均与灰尘，偏置（偏差边框）记录电子偏移。暗场曝光时间应匹配亮场。

![天文摄影帧校准与移除背景 · 文件 · Sigma 剪切 · 移除背景](./assets/controls.svg)

3. 在 **堆叠选项** 中将 **背景校准** 与 **Sigma 剪切** 配合使用。有残余热像素时可将 **阈值** 降至约 2 个标准差，过低易产生条带。单击 **堆叠** 后 **应用**。

4. 拉伸色调后，在合并的像素副本上执行 **滤镜 > 天文摄影 > 移除背景**。把手柄拖到无星天空，在渐变区域增加多个手柄，用 **输出黑阶** 保护微弱细节。
