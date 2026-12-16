---
name: capcut-compound-clip-zoom
title: "复合片段整体推近与关键帧缓出"
description: "把产品、箭头和标注合成一层，再用相同的缓出曲线控制缩放和位置。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [复合片段, 关键帧曲线, 缓出, 运镜, 推近]
sources:
  - title: "剪映创作课堂"
    url: "https://www.capcut.cn/learning"
  - title: "剪映专业版复合片段可以直接编辑了 · 哔哩哔哩"
    url: "https://www.bilibili.com/video/BV1R1421r7Eb/"
  - title: "CapCut PC Keyframe Graphs · Tongbos_EN"
    url: "https://www.youtube.com/watch?v=nVwTWbqaZJ8"
  - title: "How to Use Ease Out in CapCut for Smooth Keyframe Animation"
    url: "https://www.capcut.com/resource/how-to-use-ease-out-in-capcut-keyframes"
---

# 复合片段整体推近与关键帧缓出

给带标注的产品做推近。把运镜加在复合片段外层，箭头和文字就能一直对准产品细节。

1. 对齐产品镜头、箭头和标注，框选三层，右键选 **新建复合片段**。音乐和需要固定在画面底部的字幕留在外面。
2. 选复合片段，打开 `画面 > 基础 > 位置大小`，点 **缩放、位置** 旁的菱形。起点居中，缩放 **100%**。前进 **15 帧**，改为 **125%**，把产品拖向画面中心。

![产品和标注一起推近，外层字幕位置不变](./assets/compound.svg)

3. 右键片段选 **显示关键帧动画**，展开缩放的关键帧曲线，选中两点之间的区段，在 **预设曲线** 里选 **缓出**。
4. 给发生变化的位置轴也套用相同曲线。前段陡、末端平，推近才会慢慢停住。若产品中途横漂，检查是否只有缩放做了缓出，位置仍为线性。

![相同起止缩放值下，缓出与线性的中途进度差异](./assets/easing.svg)
