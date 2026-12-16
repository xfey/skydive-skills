---
name: inkscape-mirror-symmetry
title: "对称镜像与接缝融合"
description: "编辑一侧并让镜像几何实时跟随。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["对称镜像", "镜像线", "融合路径", "分割元素"]
sources:
  - title: "Inkscape · 入门指南 · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 源码 · lpe-mirror_symmetry.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-mirror_symmetry.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 对称镜像与接缝融合

编辑一侧并让镜像几何实时跟随。

1. 在**路径 → 路径效果**中添加**对称镜像**。选择页面中心轴或自由定义镜像线。

2. 按 **N**，拖端点倾斜镜像轴，拖中点可平移并保持角度。

![对称镜像与接缝融合 · 镜像轴 · 镜像 · 融合接缝](./assets/controls.svg)

3. 用**融合路径**跨轴接合，开启**对边融合**改用另一半作输入。注意源轮廓与轴的交点。

4. **分割元素**后关闭样式链接可单独设色。**丢弃原始路径**使结果仅保留镜像。
