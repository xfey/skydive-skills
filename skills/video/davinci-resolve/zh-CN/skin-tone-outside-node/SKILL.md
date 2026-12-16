---
name: davinci-resolve-skin-tone-outside-node
title: "用 HSL 限定器和外部节点分离肤色与背景"
description: "细化肤色蒙版，用矢量示波器判断偏色，再用反向键信号单独压冷背景。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: [肤色, HSL, 矢量示波器, 外部节点, 限定器]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 18 调色师指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-18-Colorist-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 127, 137 · Scopes and Qualifiers"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
  - title: "影视飓风 · 一小时上手达芬奇，第九集 调色界面"
    url: "https://www.youtube.com/watch?v=ChcyPE8m_SQ"
---

# 用 HSL 限定器和外部节点分离肤色与背景

先做好一级校色。肤色指示线提供色相方向，光源和肤色会影响色团与指示线的距离。

1. 在 `调色` 页按 **Option+S**（Windows **Alt+S**）添加节点。用 `限定器 > HSL` 从脸颊亮处划到暗处，用加号吸管补选遗漏的肤色。
2. 按 **Shift+Cmd+H**（Windows **Shift+Ctrl+H**）启用 `突出显示`，切到 `突出显示黑白`。收窄色相范围排除木色，再用 `蒙版优化 > 净化黑场` 去掉散点，用 `净化白场` 补小孔。
3. 切回彩色突出显示。在 `示波器 > 矢量示波器` 设置中勾选 `显示肤色指示线`。选 `曲线 > 色相对色相`，点击脸颊取样，上下微调中间点减弱偏色。

![肤色色团的角度表示色相，离圆心的距离表示饱和度](./assets/scope.svg)

4. 关闭突出显示。选中肤色节点按 **Option+O**（Windows **Alt+O**）`添加外部节点`，将新节点的 `中灰` 色轮轻推向青色。蓝色键连线自动传递反选范围。
5. 若嘴唇或耳朵发青，回到肤色节点扩大选区。墙面与肤色相近时，在同一节点加跟踪窗口限制范围。

![绿色传递图像，蓝色蒙版控制外部节点的反向选区](./assets/outside.svg)
