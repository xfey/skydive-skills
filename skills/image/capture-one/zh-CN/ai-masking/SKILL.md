---
name: capture-one-ai-masking
title: "AI 主体、背景、人物部位与智能选择"
description: "自动蒙版生成局部图层。AI 选择可单击或框选对象，将其加入指定蒙版。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["AI 蒙版", "主体", "背景", "人物", "AI 选择", "AI Masking", "Subject", "Background", "People", "AI Select"]
sources:
  - title: "AI Masking"
    url: "https://support.captureone.com/hc/en-us/articles/14055231933853-AI-Masking"
  - title: "Combine Masks"
    url: "https://support.captureone.com/hc/en-us/articles/31021514753053-Combine-Masks"
  - title: "Capture One · 最新功能和更新"
    url: "https://www.captureone.com/zh/explore-features/whats-new"
---

# AI 主体、背景、人物部位与智能选择

自动蒙版生成局部图层。AI 选择可单击或框选对象，将其加入指定蒙版。

1. 在**调整 > 图层与蒙版**点**主体**或**背景**（16.3 起）。背景蒙版选择主体后方的场景，**图像图层**仍控制全图。

2. 展开**人物**（16.5 起），选面部皮肤、身体皮肤、头发、眉毛或嘴唇。16.5.2 增加瞳孔与虹膜、巩膜。启用**分离蒙版**（16.5.5 起）分别建层。

![主体 (新建图层) · 背景 (主体周围) · 人物 (分离部位)](./assets/controls.svg)

3. 用 **AI 选择**悬停预览，单击添加或拖框限定对象。按住 **⌥**（Windows **Alt**）切换 **AI 橡皮擦**。

4. 批量时开启**编辑所有选定项**再点主体或背景。复制 AI 图层到其他照片时会逐张重新计算选区。
