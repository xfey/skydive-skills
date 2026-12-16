---
name: davinci-resolve-individual-clip-handles
title: "多个单独片段导出的头尾余量与独特文件名"
description: "把同一素材多次使用的区间分别输出，保留额外帧供后续修改切点。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: [多个单独片段, 头尾余量, 样片, 批量导出, 文件名]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 18 调色师指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-18-Colorist-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 187 · Rendering Media"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# 多个单独片段导出的头尾余量与独特文件名

**多个单独片段** 为时间线上每个剪辑区间单独生成文件。正常速度下，输出长度等于所用帧数加上两端实际可用的余量，最多延伸至源素材边界。

1. 把选段放入专用时间线。按 **Shift+8** 到 `交付 > 自定义导出 > 多个单独片段`。范围选 `整条时间线`，高位深剪辑交换可选 **QuickTime / DNxHR HQX**。
2. 在 `视频 > 高级设置` 中将前后附加帧数（Add frame handles）设为 **12**。24 fps 时两端各多半秒，受源素材边界限制。正常速度下，48 帧选段加足余量后为 **72 帧**。

![48 帧选段前后各留 12 帧](./assets/handles.svg)

3. 源文件名唯一且各只用一次时，选 `文件 > 文件名使用 > 源名称`。同一源文件有多个区间时改为 `自定义名称`，输入统一的基础文件名，勾选 `使用独特文件名`，选 `文件后缀`。
4. 视效拉片无需声音时关闭 `导出音频`。同步样片保留已链接的现场声，选 `线性 PCM`。从渲染设置菜单选 `另存为新预设`，再把作业添加到渲染队列。

![同一源片的两个区间生成不同后缀](./assets/names.svg)
