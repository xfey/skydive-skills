---
name: capcut-low-light-denoise
title: "视频降噪强度与运动细节"
description: "用移动边缘比较视频降噪强度，再提亮暗部，避免夜景出现拖影。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [视频降噪, 夜景, 噪点, 锐化, 阴影]
sources:
  - title: "How to reduce video noise in CapCut for PC - BASICS · CapCut PC"
    url: "https://www.youtube.com/watch?v=9PwC9_RUEZg"
  - title: "剪映視頻防抖處理‖高清畫質‖視頻降噪的操作技巧‖【剪映教學27】‖鑫創知識庫 · 鑫創知識庫"
    url: "https://www.youtube.com/watch?v=67qx15dLRcE"
---

# 视频降噪强度与运动细节

静止暗部便于辨认跳动噪点，移动边缘便于判断拖影。处理前后用完整预览画质对比同一区间。

1. 选取同时有暗部和运动边缘的区间，两端按 **Cmd+B**（Windows **Ctrl+B**） 分割。先将 `调节 > 锐化` 归零，避免放大噪点。

2. 打开 `画面 > 基础 > 视频降噪`，有强度档位时从较弱一档开始，等处理进度走完。

![暗部颗粒、清晰边缘和过度降噪的重影](./assets/comparison.svg)

3. 先常速播放，再按 **← / →** 检查运动轮廓。出现拖影就降低强度，只在仍能保留细节的区间加强降噪。

4. 在处理后的片段上稍提 **阴影**。若又出现块状色斑，先收回阴影再决定要不要锐化。导出几秒原尺寸查看。

![暗部轻度降噪前后示意](./assets/before-after.png)
