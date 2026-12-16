---
name: after-effects-set-matte-order
title: "设置遮罩与轨道遮罩：坐标空间与效果顺序"
description: "对齐遮罩层与目标层，决定后续效果是否处理新生成的 Alpha。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["设置遮罩", "轨道遮罩", "图层空间", "效果顺序"]
sources:
  - title: "在 After Effects 中应用通道效果"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/channel-effects.html"
  - title: "轨道遮罩和移动遮罩"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-transparency-and-compositing/work-with-track-mattes-and-traveling-mattes/track-mattes-and-traveling-mattes.html"
  - title: "After Effects 合成的预合成、嵌套和预渲染"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-compositions/precomposing-and-nesting/precomposing-nesting-pre-rendering.html"
---

# 设置遮罩与轨道遮罩：坐标空间与效果顺序

若后续效果需要在同一图层处理新 Alpha，可用 **设置遮罩**。单纯移动窗口用 **轨道遮罩** 更直接。

1. 若遮罩源与目标的尺寸或变换不同，分别按 **Shift+Cmd+C**（Windows **Shift+Ctrl+C**）预合成，将所有属性移入，两个预合成使用相同的尺寸。

2. 外层均居中，缩放 **100%**，关闭 **折叠变换**。隐藏遮罩源，给目标层加 `效果 > 通道 > 设置遮罩`。

![效果顺序、先模糊后遮罩、先遮罩后模糊、对齐源画幅](./assets/diagram.svg)

3. 在 **从图层获取遮罩** 指定来源。**用于遮罩** 选 **Alpha 通道** 或 **明亮度**。画幅匹配时关闭 **伸缩遮罩以适合**。开启 **将遮罩与原始图像合成** 可保留已有透明区域。

4. 将 **高斯模糊** 放在设置遮罩下方，图像和新 Alpha 边缘一起模糊。拖到上方则先模糊图像，再应用遮罩。

5. 要直接使用主合成中的变换结果，移除设置遮罩，按 **F4** 显示 **模式**，在目标层的 **轨道遮罩** 列选择来源。此时可直接为源层外部变换设置动画。

![先模糊后遮罩  /  先遮罩后模糊](./assets/preview.png)
