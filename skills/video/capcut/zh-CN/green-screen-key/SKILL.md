---
name: capcut-green-screen-key
title: "绿幕色度抠图与发丝修边"
description: "先用矩形蒙版排除灯架和暗角，再取色抠掉绿幕，用深浅底色检查边缘。"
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

# 绿幕色度抠图与发丝修边

绿幕边角较暗时，先把人物活动范围以外的部分裁掉，能减少需要抠掉的绿色层次。

1. 新背景放下层，绿幕放上层。选上层，打开 `画面 > 蒙版 > 矩形`，框住含手臂伸展在内的活动范围。人物走出框时，给蒙版位置加关键帧跟随。
2. 打开 `画面 > 抠像 > 色度抠图`，用取色器点肩膀旁亮度适中的绿色，避开幕布反光和发丝上的绿光。

![矩形蒙版排除灯架，在肩膀旁的中间绿色上取样](./assets/sample.svg)

3. 慢慢加大 **强度**，到最后一块绿色刚消失为止。如果衣袖先被抠穿，改取偏暗的绿色，回调强度。边缘发黑时小幅调整 **阴影**。
4. 下层依次换成浅色和深色纯色片段。有 **边缘羽化** 滑杆时从 0 开始加，刚好消掉锯齿即可。轮廓出现半透明宽边就往回收。

![强度过大损失细节，羽化过大出现虚边](./assets/edges.svg)

![绿幕原片与替换背景后的合成示意](./assets/before-after.png)
