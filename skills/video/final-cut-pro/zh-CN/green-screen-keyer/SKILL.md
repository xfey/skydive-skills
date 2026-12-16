---
name: final-cut-pro-green-screen-keyer
title: "绿幕抠像器的遮罩与溢出控制"
description: "分别处理背景取样、遮罩边缘与反射偏色。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["绿幕抠像器", "样本颜色", "溢出"]
sources:
  - title: "Apple · 使用“绿幕抠像器”效果"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver40b003bc/mac"
  - title: "Apple · 最终确定抠像"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verb8e5eacd/mac"
  - title: "Apple · 创建复杂蒙版"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verdf1d2b15a/mac"
---

# 绿幕抠像器的遮罩与溢出控制

遮罩决定透明度，溢出抑制处理保留在前景边缘的颜色。

1. 前景放在背景上方。按 **⌘5** 将“绿幕抠像器”应用到上方片段。在视频检查器中用“显示 > 遮罩”检查。

2. 选择“样本颜色”，在残留幕布颜色内部框选。若需完全手动取样，先把“强度”降至零。

![幕布取样与遮罩结果，样本颜色、遮罩、复合](./assets/diagram.svg)

3. 用“边缘”画一条从保留细节跨入移除区域的短线。拖动控制柄改变边缘柔和度。

4. 提高“填充孔”修补白色实体内的孔洞。调“边缘距离”保护细边。“收缩/展开”幅度过大会损失细节。

5. 返回“复合”。用“溢出量”消减反射绿光，再用“光融合”让背景光融入前景边缘。
