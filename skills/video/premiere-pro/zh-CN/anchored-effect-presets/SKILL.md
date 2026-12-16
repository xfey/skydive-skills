---
name: premiere-pro-anchored-effect-presets
title: "效果预设：缩放、锚定到入点与锚定到出点"
description: "控制预设关键帧在不同时长的目标剪辑上如何伸缩或保持边缘偏移。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["效果预设", "关键帧", "锚定到入点", "缩放"]
sources:
  - title: "在 Premiere 中创建效果预设 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/apply-video-effects/create-effect-presets.html"
  - title: "在 Premiere 中应用效果预设 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/apply-video-effects/apply-effect-presets.html"
  - title: "在 Premiere 中使用效果控制面板为图层添加动画 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-text-images/insert-images-and-graphics/animate-layers-using-the-effect-controls-panel.html"
---

# 效果预设：缩放、锚定到入点与锚定到出点

预设类型决定时间映射。效果参数值和插值方式随关键帧一起保存。

1. 选时间轴剪辑，按 **Shift+5** 打开**效果控件**。打开属性秒表，移动播放头再改值，添加下一个关键帧。

2. 右键关键帧选**时间插值 > 缓入**，让变化在接近该帧时减速。按住 **Cmd**（Windows **Ctrl**）单击多个效果标题可一并保存。

![缩放属性末关键帧缓入](./assets/push.svg)

3. 在面板菜单选**保存预设**并命名。**类型**选**缩放**时，各时间偏移乘以目标时长与原时长之比。时长翻倍，间距也翻倍。

4. **锚定到入点**保留首个关键帧距片头的时间，**锚定到出点**保留末关键帧距片尾的时间。两种模式都保持帧间距。

5. 按 **Shift+7** 打开**效果**，从**预设**拖至目标剪辑。**运动**等固定效果会替换已有设置，标准效果会添加新实例。

![时长翻倍时三种模式的时间映射](./assets/anchor.svg)
