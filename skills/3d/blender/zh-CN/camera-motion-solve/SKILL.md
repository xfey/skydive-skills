---
name: blender-camera-motion-solve
title: "摄像机运动解算、重投影误差与场景定向"
description: "跨景深追踪视差，优化摄像机解算，用实测尺寸确定地面与比例。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["运动追踪", "影片剪辑编辑器", "摄像机运动解算", "视差"]
sources:
  - title: "Blender 4.5 · 解算"
    url: "https://docs.blender.org/manual/zh-hans/4.5/movie_clip/tracking/clip/toolbar/solve.html"
  - title: "Blender 4.5 · 追踪"
    url: "https://docs.blender.org/manual/zh-hans/4.5/movie_clip/tracking/clip/toolbar/track.html"
---

# 摄像机运动解算、重投影误差与场景定向

镜头应在静止场景中发生平移。纯摇镜可用三脚架解算旋转，但缺少恢复真实深度的基线。

- 在影片剪辑编辑器载入镜头，点 **设置场景帧**，匹配场景帧率。已知拍摄参数时填写传感器宽度与焦距。

- 按 **Ctrl+单击** 在画面各处添加静止角点，按 **A** 全选标记，按 **Ctrl+T** 向前追踪。尽量保留 **12–20** 条分布均匀的轨迹，解算帧对共用至少八条。

- 近景远景都布点。在 **解算** 选视差明显且轨迹重叠的关键帧 A、B，也可自动选择关键帧。关闭三脚架模式。

![匹配标记 · 帧 A · 帧 B · 近景位移更大](./assets/setup-parallax.svg)

- 在`影片剪辑编辑器 → 解算`点 **摄像机运动解算**，也可用 **F3** 搜索。用 **清理轨迹 → 选择** 找出高误差轨迹，先修漂移段，再优化焦距并重新解算。

- 选三个不共线的地面解算点，在 **方向** 点 **基面**。选一点 **设置原点**，再选沿已知直线的两点 **设置 X 轴**。

- 选两个间距已知的点，输入 **距离**，点 **设置缩放**。**设置追踪场景** 根据解算结果建立摄像机和合成设置。

![地面参考 · 三点确定基面 · 两点校准比例](./assets/result-ground.svg)
