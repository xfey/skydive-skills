---
name: after-effects-water-displacement-map
title: "置换图：通道取样与水平垂直位移"
description: "预合成控制图层，把通道数值映射为各轴上的正负位移。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["置换图", "分形杂色", "通道映射", "明亮度"]
sources:
  - title: "在 After Effects 中应用扭曲效果"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/distort-effects.html"
  - title: "在 After Effect 中应用杂色和颗粒效果"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/noise-grain-effects.html"
  - title: "星美男 AE 公开课 • 89 水面反射模拟"
    url: "https://www.lookae.com/xmn-ae/"
---

# 置换图：通道取样与水平垂直位移

通道值约 50% 时不发生位移。纯黑和纯白产生方向相反的位移，幅度由各轴的最大置换值决定。

1. 分别指定目标层与控制层。让两层画幅尺寸相同可直接对齐。要生成控制图，用 **Cmd+Y**（Windows **Ctrl+Y**）新建合成大小的纯色层。

2. 动态控制图可用 `效果 > 杂色和颗粒 > 分形杂色`。在 **变换** 中关闭 **统一缩放**，分开控制横纵向细节。给 **演化** 打关键帧使纹理变化。

![垂直置换、源图像、亮度图、置换结果](./assets/diagram.svg)

3. 按 **Shift+Cmd+C**（Windows **Shift+Ctrl+C**）将生成效果和蒙版预合成，把所有属性移入。隐藏控制层。这样读取源像素时即可取得处理后的结果。

4. 给目标层加 `效果 > 扭曲 > 置换图`。在 **置换图层** 指定控制源。灰度图选 **明亮度**，也可为两个轴分别指定不同的 RGB 通道。

5. 仅做竖向位移时试 **最大水平置换 0、最大垂直置换 5–20 像素**。负值反转方向。开启 **像素回绕** 可从画面另一侧补入越界像素。

![未置换  /  垂直置换](./assets/preview.png)
