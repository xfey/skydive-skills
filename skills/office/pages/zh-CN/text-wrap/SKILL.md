---
name: pages-text-wrap
title: "文本自动换行、轮廓贴合与 Alpha 阈值"
description: "控制文字可经过的边缘，以及透明像素对换行边界的影响。"
app: pages
app_name: "Apple Pages"
app_version: "15+"
category: office
lang: zh-CN
os: [macos]
tags: ["文本自动换行", "环绕", "文本适合", "Alpha"]
sources:
  - title: "在 Mac 上的 Pages 文稿中放置带有文本的对象 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/pages/tand6205cf6d/15.1/mac/1.0"
  - title: "在 Mac 上的 Pages 文稿中编辑图像 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/pages/tan0fbbd8428/mac"
---

# 文本自动换行、轮廓贴合与 Alpha 阈值

控制文字可经过的边缘，以及透明像素对换行边界的影响。

1. 选中浮动对象，打开`格式 > 排列 > 文本自动换行`。“自动”根据对象与附近文本的相对位置决定绕排方式。

2. “环绕”允许在四周有空间的地方排文。“上方和下方”使对象两侧留空，避免出现过窄的文本条。

3. “无”允许文字与对象重叠，此时层叠顺序影响可读性。使用绕排模式时，调大“间距”可增加留白而不用改变图形大小。

![环绕（两侧均排文），上方和下方（两侧留空），文本适合（沿轮廓），无（允许重叠）](./assets/diagram.svg)

4. 点按右侧的“文本适合”按钮，让文字沿非矩形轮廓排布。需要直线边缘时改用矩形贴合。

5. 图像有透明度时，调整“Alpha”可让文字进入透明区域。不透明的白底没有透明区域，可先用`格式 > 图像 > 移除背景`。
