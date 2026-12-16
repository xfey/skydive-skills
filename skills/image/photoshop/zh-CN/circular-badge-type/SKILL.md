---
name: photoshop-circular-badge-type
title: "路径文字的内外弧排版与基线偏移"
description: "沿闭合路径排字，移动起止标记、翻转路径内外侧并校正基线。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [路径文字, 徽章, 基线偏移, 字距]
sources:
  - title: "在 Photoshop 中沿路径或在形状内添加文字 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/text-typography/text-on-paths-shapes/add-text-along-paths-or-inside-shapes.html"
  - title: "在 Photoshop 中沿路径翻转和移动文本 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/text-typography/text-on-paths-shapes/flip-or-move-text-along-a-path.html"
  - title: "在 Photoshop 中调整行距和字符间距 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/text-typography/characters-glyphs/adjust-line-and-character-spacing.html"
---

# 路径文字的内外弧排版与基线偏移

每个路径文字层都有独立的起止标记。方向或偏移量不同的弧段可分层排版。

1. 用 **钢笔工具（P）** 或 **椭圆工具（U）**，模式设为 **路径**，绘制闭合轮廓。画椭圆时按住 **Shift** 可限制为正圆。
2. 用 **横排文字工具（T）** 指向边缘。光标带波浪线时单击可沿路径排字，在内部出现圆圈时单击则建立区域文字。在 `窗口 > 段落` 设对齐方式。
3. 提交文字后按 **Cmd+J**（Windows **Ctrl+J**）复制出第二段弧形文字。用 **路径选择工具（A）** 沿路径拖动可移动文字，跨过路径拖动可翻到另一侧。

![路径方向，上弧，下弧翻转，校正基线](./assets/diagram.svg)

4. 在 `窗口 > 字符` 中用 **基线偏移** 沿路径法线调整文字。正值相对基线上移，负值下移。翻转路径内外侧后，画面上的移动方向也随之反转。
5. 用 **A** 拖动起点或终点标记限定弧长。文字溢出时扩大弧段或减小字符间距。

![路径文字，沿路径拖动，跨路径拖动，基线偏移](./assets/settings.svg)
