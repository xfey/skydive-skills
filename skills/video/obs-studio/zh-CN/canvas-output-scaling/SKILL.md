---
name: obs-studio-canvas-output-scaling
title: "画布分辨率、输出缩放与帧率"
description: "保持布局坐标稳定，单独改变输出尺寸、缩小算法与帧率。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["基础（画布）分辨率", "输出 (缩放) 分辨率", "缩小算法", "分数帧率"]
sources:
  - title: "Aspect Ratio Guide"
    url: "https://obsproject.com/zh-cn/kb/aspect-ratio-guide"
  - title: "Encoding Performance Troubleshooting"
    url: "https://obsproject.com/kb/encoding-performance-troubleshooting"
  - title: "OBS Studio · frontend · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/zh-CN.ini"
---

# 画布分辨率、输出缩放与帧率

`设置 > 视频`把排布源时使用的坐标系与送入输出流程的分辨率分开。

1. `基础（画布）分辨率`设为工作尺寸。改变它可能影响各场景取景。若只需缩小输出，可保留 1920x1080。

2. 把`输出 (缩放) 分辨率`设为 1280x720，边长缩至 2/3，像素数降至 4/9。保持宽高比一致可避免变形。

3. `缩小算法`中，`双三次插值(锐化缩放, 16 个样本)`兼顾速度和清晰度，`Lanczos插值(锐化缩放, 36 个样本)`保留细节但可能出现边缘振铃，`区域(加权和, 4/6/9个样本)`按区域加权平均。分辨率相同时无需缩小。

![1920 × 1080 画布缩小输出为 1280 × 720](./assets/diagram.svg)

4. 预设帧率用`常用帧率`。59.94 fps 可用`分数帧率`填 **60000 / 1001**。60 fps 降至 30 后，每帧预算由 16.7 增至 33.3 ms。

5. 仅当某路输出需要另一尺寸时，才在相应高级输出中使用`重新缩放输出`。二次缩放会增加开销，也可能使细边变软。
