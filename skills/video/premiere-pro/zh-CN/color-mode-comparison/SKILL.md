---
name: premiere-pro-color-mode-comparison
title: "颜色模式：片段网格、比较视图与颜色参考标记"
description: "在 Premiere 27.0 中对比调色前后、不同剪辑或固定的参考帧。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "27.0"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["颜色模式", "片段网格", "比较视图", "颜色参考"]
sources:
  - title: "Adobe Premiere 中的颜色模式"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/color-mode-fundamentals/color-mode-basics.html"
  - title: "在 Premiere 的颜色模式下打开序列"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/color-mode-fundamentals/open-a-sequence-in-color-mode.html"
  - title: "在 Premiere 中使用比较视图进行色彩匹配"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/color-mode-fundamentals/about-comparison-view.html"
---

# 颜色模式：片段网格、比较视图与颜色参考标记

Premiere 27.0 将比较视图移到**颜色**模式。已有 Lumetri 颜色效果仍可在**属性**中编辑。

1. 在**编辑**模式激活序列，从应用顶部选择**颜色**。单击**片段网格**中的缩略图设为当前剪辑。

2. 在监视器扳手菜单启用**比较视图**。单选时左侧是原始画面，右侧是调色结果。原始画面仍包含源效果。

3. 在网格中多选剪辑，从左侧**参考列表**选择次选剪辑。右侧当前剪辑接收调整。

![左半屏参考画面的来源](./assets/controls.svg)

4. 悬停监视器显示分屏控件。移动分隔线对照相应区域，在示波器中比较阴影与高光电平。

5. 在指定帧选**标记 > 添加颜色参考标记**。在**窗口 > 标记**右键该标记，选**固定为比较对象**。切换当前剪辑时参考帧仍保留在列表中。
