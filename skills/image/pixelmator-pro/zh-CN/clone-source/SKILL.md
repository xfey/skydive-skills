---
name: pixelmator-pro-clone-source
title: "克隆时固定源位置或保持对齐偏移"
description: "控制每次笔触的采样起点和复制纹理的融合方式。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["克隆", "固定源位置", "对齐偏移"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中修复和克隆图像区域"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pixc5f9d789e/5.0/mac/27"
  - title: "Mac 版 Pixelmator Pro 中的键盘快捷键和手势"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix71a3304c4/mac"
---

# 克隆时固定源位置或保持对齐偏移

1. 选择“克隆”（`O`）。按住 ⌥ 点按采样点，或拖动十字准线到该处。开启“显示源标记”跟踪取样区。

2. 取消“固定源位置”实现对齐克隆。每一笔都保留初始采样点到目标点的偏移。

3. 例如首笔从采样点右侧 40 像素开始，后续每笔都读取指针左侧 40 像素处的内容，图案因而能连续对齐。

![源标记 / 固定起点 / 保持偏移](./assets/diagram.svg)

4. 勾选“固定源位置”切换为非对齐克隆。每次落笔都从原标记开始，适合重复复制同一细节。

5. 画笔大小限定覆盖，柔和度融合边缘。降低不透明度以透出目标区域，在旁边菜单更改混合模式。

6. 需要独立补丁时新建一层（`⇧⌘N`），勾选“采样所有图层”。跨入不同纹理时按住 ⌥ 点按重新指定源点。
