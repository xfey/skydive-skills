---
name: capcut-green-screen-key
title: "色度抠图的取色、强度与边缘控制"
description: "用矩形蒙版限定取色区域，调节抠像强度、阴影与羽化，用深浅底色检查边缘。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [色度抠图, 绿幕, 抠像, 蒙版, 羽化]
sources:
  - title: "剪映专业版 · 电脑端功能介绍"
    url: "https://www.capcut.cn/"
  - title: "剪映通过颜色抠图，色度抠图 · 哔哩哔哩"
    url: "https://www.bilibili.com/video/BV1a7MSzYEeS/"
  - title: "How to Remove Green Screen on Capcut PC · Northern Viking Everyday"
    url: "https://www.youtube.com/watch?v=zDsEoEKDrrA"
  - title: "How to Remove Green Screen in CapCut: A 2025 Guide"
    url: "https://www.capcut.com/resource/how-to-remove-green-screen-in-capcut"
---

# 色度抠图的取色、强度与边缘控制

先用粗蒙版限定参与抠像的区域。排除亮度不均的外围后，用较小取色范围即可去掉背景。

1. 待抠素材放在替换背景上方。在上层打开 `画面 > 蒙版 > 矩形`，覆盖主体全部运动范围，必要时给蒙版位置打关键帧。
2. 打开 `画面 > 抠像 > 色度抠图`，用取色器在主体附近选亮度适中的背景色，避开高光和主体边缘的反射色。

![蒙版范围与典型取色点、高光点的区别](./assets/sample.svg)

3. 逐渐提高 **强度** 到背景刚好消失。前景先被抠穿时降低强度，重新取样残留背景色。边缘发黑时微调 **阴影**。
4. 下层依次换成浅色和深色纯色片段。有 **边缘羽化** 滑杆时从 0 开始加，刚好消掉锯齿即可。轮廓出现半透明宽边就往回收。

![强度过大损失细节，羽化过大出现虚边](./assets/edges.svg)

![绿幕原片与替换背景后的合成示意](./assets/before-after.png)
