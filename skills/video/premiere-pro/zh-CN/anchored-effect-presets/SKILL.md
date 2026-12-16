---
name: premiere-pro-anchored-effect-presets
title: "用锚定预设让推近动画始终保持固定帧数"
description: "保存十帧推近动画，选择锚定首尾或随新镜头等比伸缩。"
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

# 用锚定预设让推近动画始终保持固定帧数

50 帧和 100 帧的镜头都要用 10 帧推近。保存预设时的类型决定时间是否拉伸。

1. 按 **Shift+7** 从**效果**给 50 帧镜头加**变换**。按 **Shift+5** 打开**效果控件**，首帧点**缩放**秒表，设 100%。
2. 前进 10 帧，输入 **108%**。右键末关键帧，选**时间插值 > 缓入**，让推近柔和停下。

![十帧推近并缓入停稳](./assets/push.svg)

3. 选中**变换**效果标题，从面板菜单选**保存预设**，命名为“推近 10 帧”，类型选**锚定到入点**。
4. 从**效果 > 预设**将“推近 10 帧”拖到 100 帧镜头。第二个关键帧仍距开头 10 帧。若选**缩放**，推近会拉长到约 20 帧。
5. 若做退场，先在样本尾部制作动画，再选**锚定到出点**保存。末关键帧距结尾 4 帧时，套用后仍会保留这个距离。

![锚定或伸缩十帧动画](./assets/anchor.svg)
