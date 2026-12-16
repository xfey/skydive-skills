---
name: davinci-resolve-retime-speed-ramp
title: "变速控制的速度曲线、源帧位置与光流插帧"
description: "用速度点分段，区分速度曲线高度与帧位置曲线斜率，用贝塞尔手柄控制过渡并选择插帧方式。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: [重定时曲线, 变速曲线, 贝塞尔, 光流, 速度点]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 18 剪辑师指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-18-Editors-Guide.pdf"
  - title: "Blackmagic Design · DaVinci Resolve 20 Editors Guide（英文版）"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Editors-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 51 · Speed Effects"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
  - title: "影视飓风 · 关于变速的一切"
    url: "https://www.youtube.com/watch?v=OCLXaPupYpI"
  - title: "马泽法尔 · 达芬奇 20 变速逻辑"
    url: "https://www.youtube.com/watch?v=Amqwxb-938c"
---

# 变速控制的速度曲线、源帧位置与光流插帧

50 fps 素材保持原帧率放在 25 fps 时间线上，**50%** 段恰好每帧用一个原始帧。两侧渐变段可能需要插帧。

1. 按 **Shift+4** 到 `剪辑` 页选片段，按 **T** 进入修剪编辑模式让后续片段随时长移动。按 **Cmd+R**（Windows **Ctrl+R**）打开 `变速控制`，在区间两端分别点百分比菜单 → `添加速度点`。
2. 中段选 `更改速度 > 50%`，两侧保留 **100%**。拖速度点下半部移动边界，拖顶部改变左段速度。

![两个速度点框出半速段](./assets/points.svg)

3. 打开 `关键帧` 面板并切到关键帧曲线，在 `参数 > 视频` 中只显示重定时速度（Retime Speed）。曲线高度表示速度。源帧位置（Retime Frame）曲线看斜率，上升越陡越快，水平表示定格，下降表示倒放。
4. 选中两个点，点 `缓入缓出`，向两侧拉开贝塞尔手柄来延长过渡。速度曲线的水平段表示匀速。按 **A** 回到选择模式。
5. 在 `检查器 > 变速与缩放设置` 中选 `变速处理 > 光流`，`运动估计 > 增强型更好`。轮廓交叠处扭曲时，切回 `最近的帧` 比较原帧效果。

![贝塞尔手柄柔化过渡，平台保留慢动作](./assets/curve.svg)
