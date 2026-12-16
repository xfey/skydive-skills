---
name: pixelmator-pro-replace-remove-color
title: "替换或移除图像和视频中的颜色"
description: "用颜色范围、亮度和强度控制换色或透明程度。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["替换颜色", "移除颜色", "抠像"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中移除和替换图像或视频中的颜色"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pixc649f3ead/5.0/mac/27"
  - title: "在 Mac 版 Pixelmator Pro 中应用颜色调整"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/hd2gpemy5qre/mac"
---

# 替换或移除图像和视频中的颜色

1. 选择图像层或视频层，按 `A` 启用“替换颜色”。用左侧色池或吸管选取源色。

2. 点按右侧色池选择目标色。增大“范围”以涵盖背光处的变体，若牵连其他近似色则回调。

3. “强度”决定替换色与原色的混合比例。调低可保留原有色差，同时维持匹配的像素范围。

![源颜色范围 / 替换颜色 / 移除为透明](./assets/diagram.svg)

4. 需要透明区域时启用“移除颜色”，取样待去除的颜色。“颜色范围”决定纳入多少近似颜色。

5. 调整“亮度范围”保护高光和阴影。强度为 100% 时完全移除匹配色，降低强度则保留部分透明度。

6. 在下方放置对比色图层查看残边。处理视频时拖动检查多帧，光照变化可能使目标色移出范围。
