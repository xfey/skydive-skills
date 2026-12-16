---
name: keynote-shape-library
title: "拆分 SVG 图像与保存到我的形状"
description: "提取可编辑的矢量部件，将闭合轮廓和外观样式分开复用。"
app: keynote
app_name: "Apple Keynote"
app_version: "15+"
category: office
lang: zh-CN
os: [macos]
tags: ["拆分", "SVG", "保存到我的形状", "删除形状"]
sources:
  - title: "在 Mac 上的 Keynote 讲演中将形状保存到形状库 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/save-a-shape-to-the-shapes-library-tan95e0af440/16.0/mac/1.0"
  - title: "在 Mac 上的 Keynote 讲演中合并或拆分形状 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/tane80cfd59d/16.0/mac/1.0"
  - title: "在 Mac 上的 Keynote 讲演中使用对象样式 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/tanac67fc782/mac"
---

# 拆分 SVG 图像与保存到我的形状

提取可编辑的矢量部件，将闭合轮廓和外观样式分开复用。

1. 选中导入的 SVG 或复合形状，选`格式 > 形状和线条 > 拆分`。命令呈灰色说明所选对象无法拆分。

2. 若各部分仍共用边框，选`排列 > 取消成组`。选择部件或重新组合，得到闭合路径。

3. 选`格式 > 形状和线条 > 保存到我的形状`，在缩略图下方输入名称。

![拆分（SVG），闭合路径（几何形状），我的形状（复用轮廓）](./assets/diagram.svg)

4. **我的形状**保留路径、翻转与旋转，不保留大小、颜色及不透明度。外观可另存为`格式 > 样式`中的对象样式。

5. 启用 iCloud 云盘后，同一 Apple 账户的设备会同步这些形状。按住 ⌃ 点按并选**删除形状**会同步删除各设备上的该项。
