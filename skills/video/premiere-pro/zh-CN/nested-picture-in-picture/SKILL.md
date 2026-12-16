---
name: premiere-pro-nested-picture-in-picture
title: "嵌套多层画中画并整体运镜"
description: "将小窗画面和标签作为整体，复用源序列并给各个外层实例设置不同运动。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["嵌套", "画中画", "运动", "序列复用"]
sources:
  - title: "在 Premiere 中管理嵌套序列 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/edit-nested-sequences/about-nested-sequences.html"
  - title: "在 Premiere 中嵌套序列 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/edit-nested-sequences/nest-a-sequence-in-another-sequence.html"
  - title: "在 Premiere 中使用属性面板为图层添加动画 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-text-images/insert-images-and-graphics/animate-layers-using-properties-panel.html"
---

# 嵌套多层画中画并整体运镜

演示画面和标签要一起缩到主持人旁边，稍后还要把同一演示全屏重放。

1. 主持人放 V1，演示放 V2，标签放 V3。只选演示和标签，右键**嵌套**，命名为 Demo。主持人声音留在外层。
2. 选嵌套剪辑，按 **Shift+5** 展开**效果控件 > 运动**。在 1920 × 1080 序列设**缩放 40%、位置 1480, 260**，小窗落在右上。

![标签和演示画面一起移动](./assets/nest.svg)

3. 给上述参数打关键帧，前进 12 帧改为**缩放 100%、位置 960, 540**。内部标签会跟随同一运动。
4. 从**项目**将 Demo 作为嵌套序列拖到后段，得到没有外层动画的全屏实例。双击任一嵌套即可修改共用标签。
5. 源序列修改会同步到两处。若延长 Demo，需分别拉长外层出点才能露出新增帧。要改成不同文案，先在项目面板复制源序列再使用。

![嵌套整体用 12 帧放大](./assets/before-after.png)
