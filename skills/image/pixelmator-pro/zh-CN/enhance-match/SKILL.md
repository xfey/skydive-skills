---
name: pixelmator-pro-enhance-match
title: "自动增强与匹配颜色"
description: "根据当前图像或参考图的配色生成可继续修改的调整。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["自动增强", "匹配颜色", "机器学习"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中自动增强图像颜色"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix72e5d7b09/mac"
  - title: "在 Mac 版 Pixelmator Pro 中自动匹配图像颜色"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pixe0f950ccd/5.0/mac/27"
  - title: "Mac 版 Pixelmator Pro 中的键盘快捷键和手势"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix71a3304c4/mac"
---

# 自动增强与匹配颜色

1. 选中目标图层，按 `A`。点按“自动增强”（⇧⌘M，也称 ML Enhance），分析图像自身的颜色和明暗。

2. 按参考图调色时，选“格式 > 颜色调整 > 匹配颜色”。在磁盘中选择来源图像并点按“匹配颜色”。

3. “匹配颜色”传递的是配色。即使两图主体形状不同，参考图中占比很高的颜色也会影响目标图其他区域。

![目标图像 / 参考配色 / 匹配结果](./assets/diagram.svg)

4. 两项命令均会设置“白平衡”、“基本”、“色调与饱和度”、“选择性颜色”和“色彩平衡”。展开相应部分即可继续微调。

5. 整体偏色先调色温和色调。若只有一种颜色偏移过大，在“选择性颜色”中单独减小其偏移，保留其他色段。

6. 按 `⌃C` 分屏比较。要从相同起点比较两项命令，执行另一项前先按 `⌘Z` 撤销。
