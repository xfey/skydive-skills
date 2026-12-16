---
name: lightroom-classic-ai-selections
title: "人物、对象与风景的 AI 选区"
description: "AI 蒙版可把识别出的特征分成独立组，并对整批照片逐张重新计算。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["蒙版", "人物", "对象", "风景"]
sources:
  - title: "Lightroom Classic 蒙版工具"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/masking.html"
  - title: "Photoshop Lightroom Classic 中的修改照片模块选项"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/develop-module-options.html"
  - title: "What's New in Lightroom Classic 14.4, Mobile & Desktop (June 2025)? | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/whats-new-in-lightroom-2025-06/"
---

# 人物、对象与风景的 AI 选区

按 **Shift+W** 打开**修改照片 > 蒙版**。**主体**识别主要对象，**背景**选周围环境，**天空**单独估算天空区域。

1. 选**人物**，点识别出的缩览图，勾选头发、面部皮肤等特征。创建独立蒙版可分别设置纹理，合并创建则共用一套控件。
2. 选**对象**，用画笔在目标内部涂提示笔触，或用矩形框住对象。尽量避开相邻物体，再用**减去 > 画笔**修边。

![人物 · 头发 · 面部皮肤](./assets/controls.svg)

3. 选**风景**查看水面、植被、山脉等已识别项。多选后可合为一个蒙版，或给各项分别建蒙版。
4. 成组照片用**同步 > 蒙版**。AI 组件会逐张识别。前序编辑变化后，打开 **AI 编辑状态**更新过期选区，再检查固定画笔笔触。
