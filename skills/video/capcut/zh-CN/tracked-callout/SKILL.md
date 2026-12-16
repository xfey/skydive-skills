---
name: capcut-tracked-callout
title: "运动跟踪的锚点选择与遮挡重锁"
description: "为文本图层设置跟踪框、方向和缩放方式，在遮挡后重新框选目标并跟踪。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [运动跟踪, 文字跟踪, 标注, 遮挡, 跟踪漂移]
sources:
  - title: "剪映专业版 · 电脑端功能介绍"
    url: "https://www.capcut.cn/"
  - title: "电脑剪映跟踪功能使用方法 · 哔哩哔哩"
    url: "https://www.bilibili.com/video/BV1dmTEzmENy/"
  - title: "Text Motion Tracking in CapCut PC · Guidie"
    url: "https://www.youtube.com/watch?v=L_Tugj4VkAI"
  - title: "Motion Tracking Text for Moving Objects in Video"
    url: "https://www.capcut.com/create/motion-tracking-text-moving-objects-video"
---

# 运动跟踪的锚点选择与遮挡重锁

跟踪框决定从哪处图像细节提取运动，文字的初始位置决定标注与跟踪目标的偏移。

1. 点 `文本 > 新建文本` 添加标注。拖动文本片段两端，限定目标连续可见的区间。向前跟踪时播放头停在首个清晰帧。
2. 选中 **文本片段**，打开 `跟踪 > 运动跟踪`。拖动黄色跟踪框的边角，框住主体上稳定且反差明显的细节。排除背景运动，再单独调整文字位置。

![跟踪框锁定锚点，文字与锚点保持偏移](./assets/target.svg)

3. 将 **跟踪方向** 设为 **向前**，点 **开始跟踪**。需要固定字号时关闭 **缩放**。发生漂移时将区间裁到最后一个稳定帧，重新分析该段。
4. 完全遮挡期间不显示标注。目标重新清晰的第一帧另建文本片段，保持原样式和偏移，重新框选同一特征，再向前跟踪。

![以完全遮挡区间为界，分两段跟踪](./assets/passes.svg)
