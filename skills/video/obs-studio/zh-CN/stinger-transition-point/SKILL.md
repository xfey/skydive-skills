---
name: obs-studio-stinger-transition-point
title: "插入视频转场的转换点与音频淡变"
description: "把场景切点藏在视频完全遮挡画面的时刻，单独选择声音淡变方式。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["插入视频", "转换点", "音频淡入淡出样式"]
sources:
  - title: "Track Matte Stinger Transitions"
    url: "https://obsproject.com/zh-cn/kb/track-matte-stinger-transitions"
  - title: "OBS Studio · obs-transitions · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-transitions/data/locale/zh-CN.ini"
---

# 插入视频转场的转换点与音频淡变

常规 Stinger（毒刺转场）在两个场景上方播放视频，底层画面只切换一次。总时长来自视频本身。

1. 在`转场动画`点 + 选`插入视频`，指定`视频文件`。需要露出底层的位置应含透明通道。单切点模式下关闭`使用轨迹遮罩`。

2. 找出覆盖层完全挡住画布的区间。若第 400 至 600 ms 完全遮挡，可把`转换点`放在 500 ms 附近。

3. `转换点类型`选`时长`时按毫秒，选`帧`时按帧。换算公式为 **毫秒 = 1000 × 经过帧数 / 素材帧率**。30 fps 下经过 15 帧就是 500 ms。

![400 至 600 毫秒的完全遮挡覆盖 500 毫秒切点，下方为音频交叉淡变](./assets/diagram.svg)

4. `音频淡入淡出样式`选`淡出到转换点然后淡入`可在切点分开两侧场景声音，选`交叉淡入淡出`则混合两侧声音。转场视频自带的音频是独立信号。

5. 可用时，`将视频预载到内存`会以更多内存换取较少的启动读取。不同区域需要分时切换时，改用`使用轨迹遮罩`。
