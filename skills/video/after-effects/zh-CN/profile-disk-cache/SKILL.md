---
name: after-effects-profile-disk-cache
title: "合成分析器与磁盘缓存设置"
description: "读取各层渲染时间，定位高耗时效果，为可复用的帧配置缓存空间。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["合成分析器", "渲染时间", "磁盘缓存", "性能优化"]
sources:
  - title: "查看合成的详细性能信息"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-compositions/composition-profiler/composition-profiler.html"
  - title: "在 After Effects 中设置首选项"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/get-started/preferences-and-settings/preferences.html"
  - title: "School of Motion • What is the After Effects Disk Cache"
    url: "https://schoolofmotion.com/blog/after-effects-disk-cache"
---

# 合成分析器与磁盘缓存设置

首遍计算慢和重复播放慢需要分开判断。用相同分辨率下未缓存的帧作比较。

1. 停在复杂帧，固定合成预览分辨率，关闭 **自适应分辨率**。点 **时间轴** 左下角的蜗牛图标，显示 **渲染时间**。

2. 展开耗时最高的图层及 **效果**。若是预合成，打开内层时间轴查耗时项。缓存命中后的读数可能低估首遍耗时。

![帧耗时、图层总计、效果耗时、已缓存帧](./assets/diagram.svg)

3. 切换可疑效果的 **fx**，对比相邻、复杂度相近的未缓存帧。恢复效果，若该部分已定稿又反复引用，可先预渲染。

4. 打开 `After Effects > 设置 > 磁盘`（Windows `编辑 > 首选项 > 磁盘`）。较早版本位于 **媒体和磁盘缓存**。勾选 **启用磁盘缓存**，用 **选择文件夹** 指向快速固态盘。

5. 把 **磁盘缓存最大容量** 设在可用空间以内，给素材和输出留余量。连续预览同一工作区域两遍，蓝色缓存条表示可复用的磁盘帧。
