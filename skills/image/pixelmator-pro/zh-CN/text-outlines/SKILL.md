---
name: pixelmator-pro-text-outlines
title: "空心文字、矢量轮廓与像素转换"
description: "按后续需要保留文字编辑、开放定位点或转成像素进行润饰。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["轮廓", "转换为形状", "转换为像素"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中将文本转换为形状或像素图层"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix813373f6a/mac"
  - title: "在 Mac 版 Pixelmator Pro 中编辑矢量路径"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix96f612bcc/mac"
  - title: "Convert text into an outline"
    url: "https://support.pixelmator.com/pixelmator-pro-user-guide/use-the-type-tool/convert-text-into-an-outline"
---

# 空心文字、矢量轮廓与像素转换

1. 选择文本图层。空心字符用“格式 > 字体 > 轮廓”。这是字体外观命令，仍可用键入工具改字。

2. 改变图层类型前用 `⌘J` 复制并隐藏原层。先在可编辑文字上确定字体、换行和字距。

3. 选“格式 > 转换为形状”得到可缩放字形。新层保存矢量几何，无法继续插入文字或调整字体。

![空心文字 / 形状定位点 / 像素边缘](./assets/diagram.svg)

4. 按 `V`，按住 ⌃ 点按形状，选“设为可编辑”。拖动定位点或方向控制柄。需精细控制时连按线段增加点。

5. 要栅格结果，从文本层选“格式 > 转换为像素”。先定好输出尺寸，转换后的边缘取决于像素分辨率。

6. 用“擦除”（`E`）或润饰笔刷处理像素层。需要改字时显示保留的文本层，修正后重新转换。
