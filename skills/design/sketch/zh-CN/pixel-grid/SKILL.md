---
name: sketch-pixel-grid
title: "像素预览、网格与取整"
description: "区分栅格预览与像素网格，为锚点选择整像素、半像素或四分之一像素吸附。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["像素网格", "像素对齐", "取整", "锚点吸附"]
sources:
  - title: "The Canvas"
    url: "https://www.sketch.com/docs/interface-and-settings/the-mac-app-interface/the-canvas/"
  - title: "Vector editing"
    url: "https://www.sketch.com/docs/designing/vector-editing/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# 像素预览、网格与取整

用 **View → Canvas → Show Pixels on Zoom**（⌃P）在超过 100% 时预览像素。**Show Pixel Grid on Zoom**（⌃X）在超过 600% 时显示格线。

- 放大至 600% 以上并同时开启两项。把轮廓与格线对照，居中描边还要看外沿。

- 按 1× 输出时，1 px 居中描边的轴线若在 x = 10，就覆盖 9.5–10.5。移到 10.5 即可完整覆盖 10 到 11 这一格。

![居中 1 像素描边在整数坐标上横跨两格](./assets/pixel-grid.svg)

- **Arrange → Fit Layers to Pixel Bounds**（⌃⌘X）切换全局像素对齐。显示预览或格线不会改变这项设置。

- 用 **Round to Pixel**（⇧⌘P）将所选层的位置和尺寸取整。开启像素对齐且有可取整的值时，检查器才显示按钮。

- 选形状按 **Return** 编辑锚点。**⌥1** 自由放置，**⌥2** 吸附整像素，**⌥3** 吸附半像素，**⌥4** 吸附四分之一像素。
