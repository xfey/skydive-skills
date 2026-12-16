---
name: final-cut-pro-angle-editor
title: "角度编辑器的监视与同步修正"
description: "根据参考帧重新对齐整个角度或单段录制。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["角度编辑器", "监视角度", "多机位"]
sources:
  - title: "Apple · 同步和调整摄像机角度"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver23c76b1a/mac"
  - title: "Apple · 编辑多机位片段"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver23c76d65/mac"
---

# 角度编辑器的监视与同步修正

角度编辑器修改父多机位片段，引用它的每处剪辑都会继承调整。

1. 连按多机位片段，浏览参考角度时按 **⇧V** 监视其画面。浏览某个角度时按 **⇧A** 切换音频监听。

2. 把播放头停在参考位置。在错位角度名称旁的菜单中选择“同步到监视角度”。

![对齐监视角度，参考角度、错位角度、播放头](./assets/diagram.svg)

3. 浏览到左侧画面与右侧参考帧吻合，点按以移动整个角度，保留各段间距。点按“完成”。

4. 若要按波形对齐，在同一菜单中选择“将角度同步到监视角度”。要单独对齐一段录制，仅选中该片段并选“同步选择到监视角度”。监视角度中应无所选部分。

5. 按 **⌘[** 返回。在项目的角度检视器中更改某个剪切点的活跃机位。
