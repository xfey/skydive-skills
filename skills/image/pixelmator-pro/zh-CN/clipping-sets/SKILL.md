---
name: pixelmator-pro-clipping-sets
title: "剪裁集与基准图层边界"
description: "将内容限定在可编辑的文本或形状内，分别移动上下两层。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["剪裁蒙版", "基准图层", "排列"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中创建剪裁蒙版"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix8c3811aa7/5.0/mac/27"
  - title: "Mac 版 Pixelmator Pro 中的键盘快捷键和手势"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix71a3304c4/mac"
---

# 剪裁集与基准图层边界

1. 在“图层”中把基准图层放在内容层正下方。按 `⌘[` 或 `⌘]` 让所选层后移或前移一位。

2. 按住 ⌃ 点按上层，选“创建剪裁蒙版”（⌥⌘G）。也可按住 ⌥ 点按两层之间的分隔线。

3. 基准层提供轮廓，字形里的透明孔洞依然镂空。实心矩形基准层只能沿外边缘剪裁。

![上方图像 / 基准层轮廓 / 剪裁结果](./assets/diagram.svg)

4. 选中上层，用“排列”（`V`）拖移改变取景。若上层移开，未被覆盖的部分会露出基准层本身。

5. 编辑下层文本或形状即可改变开口。要整体平移，先同时选中两层。

6. 按住 ⌃ 点按被剪裁的图层，选“释放剪裁蒙版”。上层保持当前位置，边界外的内容重新显示。
