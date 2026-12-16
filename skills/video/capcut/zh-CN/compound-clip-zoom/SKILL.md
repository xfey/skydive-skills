---
name: capcut-compound-clip-zoom
title: "复合片段的整体变换与关键帧缓出"
description: "将同步的画面与图文嵌套，在复合片段外层统一缩放和位置曲线。"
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

# 复合片段的整体变换与关键帧缓出

外层变换让内部各层按同一比例缩放、位移。双击进入复合片段可单独编辑某一层，保留外层动画。

1. 对齐视频和叠加层。框选需要同步运动的片段，右键 **新建复合片段**。固定在画布上的元素留在外层。
2. 选中复合片段，在 `画面 > 基础 > 位置大小` 点 **缩放、位置** 旁的菱形。起点居中设 **100%**，前进 **15 帧** 设 **125%**，在播放器拖动画面校准构图中心。

![嵌套图层整体变换，外部字幕位置不变](./assets/compound.svg)

3. 右键片段选 **显示关键帧动画**，展开缩放的关键帧曲线，选中两点之间的区段，在 **预设曲线** 里选 **缓出**。
4. 给发生变化的位置轴也套用相同曲线。末端越平，变化越慢。缩放缓出而位置仍为线性时，中途容易横漂。

![相同起止缩放值下，缓出与线性的中途进度差异](./assets/easing.svg)
