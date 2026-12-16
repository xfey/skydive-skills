---
name: capcut-tracked-callout
title: "让文字跟踪骑手，遮挡后重新锁定"
description: "用运动跟踪把文字标注绑到头盔贴纸上，分两段跟踪避免遮挡后跑偏。"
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

# 让文字跟踪骑手，遮挡后重新锁定

骑手经过树干时，选头盔上有反差的贴纸做跟踪目标。文字放在头盔上方，留出看清贴纸的空间。

1. 点 `文本 > 新建文本` 做标注。把文本尾端裁到树干挡住头盔之前，播放头停在这段文字的第一帧。
2. 选中 **文本片段**，打开 `跟踪 > 运动跟踪`。在播放器里缩小黄色跟踪框，框住贴纸，四边都留在头盔内，排除移动的背景。

![黄色跟踪框锁定头盔贴纸，标注在框外](./assets/target.svg)

3. **跟踪方向** 选 **向前**，点 **开始跟踪**。想让字号稳定就关闭 **缩放**。若文字逐渐飘向背景，把文本裁到最后一帧跟得准的位置再跟踪。
4. 完全遮挡期间留空。头盔重新露出的第一帧新建一段同样式文字，重新框住贴纸，再向前跟踪一次。

![树干遮挡期间留空，前后分两次跟踪](./assets/passes.svg)
