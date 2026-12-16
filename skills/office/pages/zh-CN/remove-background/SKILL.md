---
name: pages-remove-background
title: "移除背景与即时 Alpha 选色"
description: "按相近颜色去除连续或分散的区域，找回误删的边缘。"
app: pages
app_name: "Apple Pages"
app_version: "15+"
category: office
lang: zh-CN
os: [macos]
tags: ["移除背景", "即时 Alpha", "透明度"]
sources:
  - title: "在 Mac 上的 Pages 文稿中编辑图像 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/pages/tan0fbbd8428/mac"
  - title: "在 Mac 上的 Pages 文稿中放置带有文本的对象 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/pages/tand6205cf6d/15.1/mac/1.0"
---

# 移除背景与即时 Alpha 选色

按相近颜色去除连续或分散的区域，找回误删的边缘。

1. 选择位图，点按`格式 > 图像 > 移除背景`。这是当前版本中常称为“即时 Alpha”的去色功能入口。条件允许时会自动移除背景。

2. 在残留颜色上缓慢拖移。拖移距离增加时，遮罩会扩展到颜色相近的区域。在选区侵入主体前松开。

3. 按住 ⌥ 拖过一种颜色可移除图中该颜色的所有区域，包括分散色块。主体含相同色调时，普通拖移只处理相连区域。

![拖移（邻近颜色），按住 Option 拖移（所有匹配区域），按住 Shift 拖移（恢复细节）](./assets/diagram.svg)

4. 按住 ⇧ 拖过被去色区域可补回颜色。“还原”会撤销此控制中的全部更改。点按“完成”保留抠图。

5. 要让文字进入透明区，使用`排列 > 文本自动换行 > 环绕`，选择贴合轮廓的“文本适合”并调整“Alpha”。这些设置只改变排文边界，不改动图像像素。
