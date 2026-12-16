---
name: pixelmator-pro-subject-background
title: "选择主体、移除背景与隐藏背景"
description: "按后续编辑需要生成选区、删除背景像素或保留可编辑蒙版。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["选择主体", "移除背景", "蒙版"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中创建智能选区"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pixefcaa405e/mac"
  - title: "在 Mac 版 Pixelmator Pro 中移除或隐藏图像背景"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix9c48d501c/mac"
  - title: "在 Mac 版 Pixelmator Pro 中添加和编辑位图蒙版"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix9feaf6a04/5.0/mac/27"
  - title: "Mac 版 Pixelmator Pro 中的键盘快捷键和手势"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix71a3304c4/mac"
---

# 选择主体、移除背景与隐藏背景

1. 选中目标层，选“编辑 > 选择主体”（⌃S）。此时只有选区轮廓发生变化，像素仍完整。

2. 若要根据合成结果识别主体，启用选择工具，按住 ⌥ 点按面板中的“选择主体”，将所有图层纳入分析。

3. 用“编辑 > 选择和蒙版”（⌥⌘R）先修正边缘。选择输出“蒙版”，让选区内的内容保持可见。

![主体选区 / 删除像素 / 图层蒙版](./assets/diagram.svg)

4. 在图像层点按工具栏的“移除背景”（⇧Delete）可直接删除检测到的背景，误判的细节也会一并删除。

5. 按住 ⌥ 点按“移除背景”，或用“图层”边栏的“蒙版 > 隐藏背景”保留像素。在蒙版上涂白可恢复遗漏细节。

6. 对群组直接移除也会生成蒙版。需要各层独立的轮廓时，在组内逐层执行。
