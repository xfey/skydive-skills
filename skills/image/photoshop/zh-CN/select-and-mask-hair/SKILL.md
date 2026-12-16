---
name: photoshop-select-and-mask-hair
title: "选择并遮住与通道抠发丝"
description: "先细化主体轮廓，再用单色通道的灰度局部补回发丝和半透明边缘。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [选择并遮住, 通道抠图, 抠发丝, 半透明, 图层蒙版]
sources:
  - title: "在 Photoshop 中细化头发选区"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/make-selections/automatic-color-based-selections/make-improved-hair-selections.html"
  - title: "在 Photoshop 中优化选区"
    url: "https://helpx.adobe.com/cn/photoshop/using/select-mask.html"
  - title: "在 Adobe Photoshop 中存储选区和 Alpha 通道模板"
    url: "https://helpx.adobe.com/cn/photoshop/using/saving-selections-alpha-channel-masks.html"
  - title: "Photoshop 中的通道计算"
    url: "https://helpx.adobe.com/cn/photoshop/using/channel-calculations.html"
  - title: "ps通道抠出复杂的头发教程 - 通道抠图 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/108109.html"
---

# 选择并遮住与通道抠发丝

实体轮廓用选区处理，逆光碎发和薄纱的半透明细节可以从反差最大的通道中找回。

1. 选 `选择 > 主体`，再按 **Option+Cmd+R**（Windows **Alt+Ctrl+R**）进入 `选择 > 选择并遮住`。先试 **调整头发**（新版帮助称 **细化头发**），再切换 **视图** 中的 **黑底** 和 **白底** 查看边缘。
2. 在 100% 视图下，将 **边缘检测** 的 **半径** 设为 **1–3 像素**。肩部硬边与发丝并存时勾选 **智能半径**。用 **调整边缘画笔工具（R）** 跨着轮廓刷一条窄带。碎发区域的 **平滑** 和 **对比度** 保持 0。选 **输出到 > 图层蒙版**。

![画笔只刷过同时包含发丝与背景的窄带](./assets/edge.svg)

3. 若漏掉一缕头发，按住 **Shift** 单击新蒙版以停用它。在 `窗口 > 通道` 比较红、绿、蓝通道，将反差最大的通道拖到 **创建新通道** 按钮。若头发暗、背景亮，选中副本，按 **Cmd+I**（Windows **Ctrl+I**）反相。
4. 按 **Cmd+L**（Windows **Ctrl+L**）打开 `图像 > 调整 > 色阶`。内移黑白场滑块，让背景变黑、实发变白，保留细发中的灰阶。
5. 单击 RGB，回到图层面板，按住 **Shift** 单击重新启用蒙版，再选中蒙版缩略图。用 **套索工具（L）** 设 **羽化 1–2 像素**，只圈住缺失的发束，从实发和纯背景处闭合。选 `图像 > 应用图像`，源为当前文档，**图层** 选 **合并图层**，**通道** 选调好的副本，取消 **反相**，**混合** 选 **正常**，**不透明度 100%**。按 **Cmd+D**（Windows **Ctrl+D**）取消选择。只有圈内的蒙版会被替换。

![灰度通道的黑白方向和蒙版局部替换范围](./assets/channel.svg)
