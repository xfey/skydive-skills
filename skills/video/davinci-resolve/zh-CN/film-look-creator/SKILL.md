---
name: davinci-resolve-film-look-creator
title: "胶片外观创建器的色彩混合与特效混合"
description: "分开调节基础胶片响应、色彩调整与空间特效，提取可写入 LUT 的部分。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["胶片外观创建器", "Studio", "颗粒", "LUT"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 3485–3489"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=3485"
---

# 胶片外观创建器的色彩混合与特效混合

Studio 的 **Film Look Creator** 将色彩变换与空间、时间特效组合起来，输入和输出默认沿用时间线色彩空间。

1. 按 **Shift+6** 到调色页，按 **Option+S**（Windows **Alt+S**）添加串行节点。在 `特效` 搜索 `Film Look Creator`，拖到节点。先选预设，再微调参数。

2. 在色彩空间覆盖设置中，将输入色域和伽马与本节点收到的信号匹配。输出需符合下游要求，尤其是放在两个 CST 之间时。

3. 用 `Clean Slate` 从无基础胶片风格的状态开始。胶片外观混合控制基础响应，色彩混合还包含色彩设置和分离色调。

![基础胶片响应、色彩混合与空间特效分别控制](./assets/diagram.svg)

4. 把特效混合降到 **0%** 单看色彩，再向 **100%** 增加。颗粒数量控制强度，大小控制尺度，饱和度为 **0** 时颗粒为黑白。

5. 生成 LUT 前启用 `3D LUT Compatible`。颗粒、辉光与逐帧闪烁需保留实时特效或渲染进画面。
