---
name: obs-studio-stinger-track-matte
title: "轨迹遮罩布局与逐像素混合"
description: "把转场覆盖层与同步遮罩打包，用灰度控制两侧场景的可见度。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["插入视频", "使用轨迹遮罩", "遮罩布局"]
sources:
  - title: "Track Matte Stinger Transitions"
    url: "https://obsproject.com/zh-cn/kb/track-matte-stinger-transitions"
  - title: "OBS Studio · obs-transitions · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-transitions/data/locale/zh-CN.ini"
---

# 轨迹遮罩布局与逐像素混合

轨迹遮罩用动态灰度混合取代单一画面切点。装饰性覆盖层仍处于混合结果上方。

1. 在`转场动画`添加`插入视频`。选择`视频文件`，启用`使用轨迹遮罩`，展开`遮罩布局`。

2. 横向排列选`相同文件，并排显示(插入视频在左，轨迹遮罩在右)`。两幅 1920 × 1080 画面合成一个 3840 × 1080 文件。

3. 纵向排列选`相同文件，堆叠显示(插入视频在上，轨迹遮罩在下)`，尺寸为 1920 × 2160。单文件让两部分始终取自同一解码帧。

![并排的覆盖层和遮罩把场景 A 与 B 沿对角线分隔](./assets/diagram.svg)

4. 黑色保留原场景 A，白色显示新场景 B。遮罩归一化为 m 后，混合结果为 **(1−m)A + mB**。`反转遮罩颜色`可交换两者。

5. 分文件时另设`轨迹遮罩视频文件`，保持时间和帧率一致以减少漂移。无需覆盖层时选`仅蒙板`，仅使用遮罩。
