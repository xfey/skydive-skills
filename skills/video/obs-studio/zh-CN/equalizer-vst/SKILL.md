---
name: obs-studio-equalizer-vst
title: "三段均衡与 VST 2.x 效果"
description: "调整宽频段音色，或在源滤镜链中插入兼容的外部处理器。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["3段式均衡器", "VST 2.x 插件", "打开插件界面"]
sources:
  - title: "Filters Guide"
    url: "https://obsproject.com/zh-cn/kb/filters-guide"
  - title: "Plugins Guide"
    url: "https://obsproject.com/zh-cn/kb/plugins-guide"
  - title: "OBS Studio · obs-filters · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-filters/data/locale/zh-CN.ini"
  - title: "OBS Studio · obs-vst · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-vst/data/locale/zh-CN.ini"
---

# 三段均衡与 VST 2.x 效果

内置均衡器提供三段增益。VST 效果可在自己的编辑界面中提供可调频率、带宽等参数。

1. 从`混音器`的源菜单打开`滤镜`，点 + 选`3段式均衡器`。先将三个频段全部设为 0 dB。

2. `低`调低频厚度，`中`调人声主体，`高`调明亮度。可先改变 2–3 dB。提升任一频段都会消耗峰值余量。

3. 需要更细控制时添加`VST 2.x 插件`，选择与 OBS 进程架构匹配的已安装效果。仅安装 VST3 或 Audio Unit 的插件不会出现在此 VST2 列表。

![低、中、高三段增益分别为 −3、0、+2 dB](./assets/diagram.svg)

4. 点`打开插件界面`修改参数。`关闭插件界面`只关编辑器，效果仍继续处理。点击滤镜眼睛图标可旁通。

5. 校正均衡放在压缩前可改变检测信号。塑形均衡放在压缩后可独立调音色，最后再限幅。
