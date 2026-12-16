---
name: pixelmator-pro-levels-curves
title: "色阶端点与曲线控制点"
description: "调整阴影、四分色调与高光映射，控制各通道的对比度。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["色阶", "曲线", "亮度"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中调整色阶"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pixd88337f00/5.0/mac/27"
  - title: "在 Mac 版 Pixelmator Pro 中调整色调曲线"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix0accab39b/5.0/mac/27"
  - title: "Mac 版 Pixelmator Pro 中的键盘快捷键和手势"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix71a3304c4/mac"
---

# 色阶端点与曲线控制点

1. 按 `A`，再按 `⌘L` 启用“色阶”。RGB 同调三通道，亮度模式保持饱和度，单通道可校正偏色。

2. 把黑点向右、白点向左移到直方图有效数据的起点。越过端点的数据归为纯黑或纯白，避免切入含有细节的峰值。

3. 中间控制柄左移提亮中间调，右移压暗。四分色调控制柄可调整两侧区间，主要控制点保持不动。

![线性映射 / 增强对比 / 提亮阴影](./assets/diagram.svg)

4. 按 `⌘K` 打开“曲线”。输入从左到右由暗变亮。点按添加控制点，上拖提亮，下拖压暗，拖出图表删除。

5. 压低阴影点并抬高高光点，让 S 曲线中段变陡。反向操作可压缩对比。添加锚点可固定相邻色调。

6. 在红、绿、蓝通道上抬高控制点增加本色，降低则分别偏青、洋红或黄。灰色吸管会联动各通道中和取样区。
