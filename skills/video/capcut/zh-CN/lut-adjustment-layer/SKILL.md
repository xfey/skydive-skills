---
name: capcut-lut-adjustment-layer
title: "LUT 色彩还原与跨片段调节层"
description: "只给灰片加对应机型的还原 LUT，再用自定义调节覆盖不同机位。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [还原 LUT, 自定义调节, 调节层, 灰片, Rec.709]
sources:
  - title: "How to Add a LUT to CapCut on Desktop · Gamut"
    url: "https://www.youtube.com/watch?v=mBwSbWQRWJ0"
  - title: "剪映电脑版调色教程｜S-Log3灰片还原到Rec.709与调节层顺序 · 爱叨叨的老张"
    url: "https://www.youtube.com/watch?v=TD08FXOqYtI"
  - title: "Master Capcut Color Grading in 30 Minutes · Content Creators"
    url: "https://www.youtube.com/watch?v=6ZQLtduEbZ4"
---

# LUT 色彩还原与跨片段调节层

还原 LUT 对应特定的输入伽马和色域。调节层按时间范围影响下方画面，适合在逐段还原之后统一风格。

1. 选中灰片，在 `调节 > 基础 > LUT` 导入匹配伽马和色域的 **.cube**，如 S-Log3/S-Gamut3.Cine 转 Rec.709。部分版本从上方 `调节 > LUT` 导入。

2. 按还原 LUT 的设计强度应用一次。若拖入后生成独立条带，把两端裁齐灰片。分别在原片上校正白平衡和曝光。

![单段还原与跨片段调节的作用范围](./assets/tracks.svg)

3. 从 `调节 > 自定义调节` 拖一条调节层到目标素材上方、标题下方。拖动两端限定作用区间，可从 **对比度 +8、饱和度 −5** 试起。

4. 开关调节层比较效果。单段曝光异常在原片上修正。切点后需要独立参数时，选中调节层按 **Cmd+B**（Windows **Ctrl+B**） 分割。

![灰片与还原后的反差示意](./assets/before-after.png)
