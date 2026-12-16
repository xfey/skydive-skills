---
name: pixelmator-pro-quick-color-range
title: "快速选区、相邻颜色与选择颜色范围"
description: "按对象边缘、相连色块或分散在画面各处的相近颜色建立选区。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["快速选区", "颜色选区", "范围"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中创建智能选区"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pixefcaa405e/mac"
  - title: "Mac 版 Pixelmator Pro 中的键盘快捷键和手势"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix71a3304c4/mac"
---

# 快速选区、相邻颜色与选择颜色范围

1. 选“快速选区”（`Q`），在对象内部拖移，工具会根据纹理和颜色寻找边界。进入狭窄区域前调小“画笔大小”。

2. 用“工具 > 选择 > 颜色选区”（`W`）选择相连像素。从代表色起拖，继续拖移可纳入更多相邻色调。

3. 对分散色块选“编辑 > 选择颜色范围”。点按画布或面板色池，增大“范围”直至纳入所需色差。

![画笔识别 · Q / 相邻色块 · W / 全部匹配](./assets/diagram.svg)

4. “采样所有图层”分析可见合成图像。取消勾选后即使其他层遮住当前层，也只分析当前层。

5. 两种按颜色选择的工具均可启用“平滑边缘”减少锯齿。远处同色对象误入时缩小“范围”。

6. 局部修补时保留选区，切换到“快速选区”。按住 ⇧ 拖移补选，按住 ⌥ 拖移减去溢出部分。
