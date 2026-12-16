---
name: after-effects-spectrum-ring
title: "音频频谱：路径、频段与时间采样"
description: "将音频频谱沿直线或蒙版路径显示，调节频率范围、频段密度和时间偏移。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["音频频谱", "音乐可视化", "蒙版", "频段"]
sources:
  - title: "在 After Effects 中生成效果"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/generate-effects.html"
---

# 音频频谱：路径、频段与时间采样

**路径 > 无** 时，起始点和结束点定义直线频谱。指定蒙版后，频段沿蒙版轮廓分布。

1. 若音频已伸缩或加效果，按 **Shift+Cmd+C**（Windows **Shift+Ctrl+C**）预合成，将所有属性移入。把音频层命名为 `Mix`。

2. 按 **Cmd+Y**（Windows **Ctrl+Y**）新建合成大小的纯色层。曲线频谱可在纯色层上画蒙版，将蒙版模式设为 **无**，避免裁切效果。

![环形音频频谱、蒙版路径、64 频段、128 频段](./assets/diagram.svg)

3. 添加 `效果 > 生成 > 音频频谱`。选 **音频层 > Mix**，在 **路径** 指定蒙版，关闭 **在原始图像上合成**。从单点生成径向图时开启 **使用极坐标路径**，沿已绘制蒙版时关闭。

4. 按赫兹设置 **起始频率** 和 **结束频率**。**频段** 可试 **64–128**，配合 **最大高度** 和 **粗细** 拉开间隔。**面选项** 可选 A 面、B 面或两面同时显示。

5. 缩短 **音频持续时间** 加快响应。连按 **LL** 显示波形，对照峰值以毫秒调整 **音频偏移**。25 帧/秒时一帧是 40 毫秒。
