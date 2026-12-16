---
name: obs-studio-expander-detection
title: "扩展效果的比率与检测方式"
description: "按比例衰减轻声信号，通过均方根或峰值检测控制开启响应。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["扩展效果", "检测", "RMS"]
sources:
  - title: "Expander Filter"
    url: "https://obsproject.com/zh-cn/kb/expander-filter"
  - title: "OBS Studio · obs-filters · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-filters/data/locale/zh-CN.ini"
---

# 扩展效果的比率与检测方式

向下扩展会拉大低电平信号与阈值的距离。未加输出增益时，高于阈值的部分保持原电平。

1. 在`混音器`打开源菜单，选`滤镜`并添加`扩展效果`。`预设`选`扩展效果`可渐进衰减，选`门限`则以更高比率起步。

2. `阈值`设在残余噪声之上、轻声之下。`比率`为 **2∶1** 时，稳定输入低于阈值 10 dB，输出就低于阈值 20 dB。

3. 阈值为 −40 dB 时，−50 dB 的稳定输入约变为 −60 dB。此计算假设`输出增益`为 0 dB。

![阈值为 −40 dB 时，2∶1 扩展将 −50 dB 降至 −60 dB](./assets/diagram.svg)

4. `检测`选`均方根`可按短时平均电平判断，选`峰值`则对瞬态更敏感。孤立的点击声可能触发峰值检测。

5. 可用 5–10 ms 的`起效时间`恢复人声，50–150 ms 的`释放时间`压低句间底噪。释放越长，保留的环境声越多。
