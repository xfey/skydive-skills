---
name: pixelmator-pro-adjustment-layers
title: "颜色调整图层、蒙版与预置"
description: "把调色限定到单层或应用于下方各层，并保存可复用的控制设置。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["颜色调整", "剪裁", "预置"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中应用颜色调整"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/hd2gpemy5qre/mac"
  - title: "在 Mac 版 Pixelmator Pro 中应用颜色调整预置"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix20726fa4e/mac"
  - title: "Color adjustments and effects layers"
    url: "https://support.pixelmator.com/pixelmator-pro-user-guide/work-with-layers/color-adjustments-and-effects-layers"
---

# 颜色调整图层、蒙版与预置

1. 选中一个或多个内容层，按 `A`。“颜色调整”设置保留在各层，可随时修改。空图层与效果图层不能直接添加颜色调整。

2. 选“插入 > 颜色调整”（⇧⌘A）或点按面板顶部的“添加”。新图层置于所选层上方，影响下方所有内容。

3. 将要排除的图层放在调整层上方。仅调整一层时，按住 ⌥ 点按“添加”创建剪裁调整层，或按住 ⌥ 点按与基准层的分界线。

![直接调整 / 影响下方各层 / 剪裁至单层](./assets/diagram.svg)

4. 给调整层添加蒙版，在要显示原色的区域涂黑。降低调整层不透明度可同时减弱所有启用的校正。

5. 使用“颜色调整”时按住 `⌃M` 看原图，按 `⌃C` 进行分屏对比。切换调整层可见性可对比整层效果。

6. 在缩略图上方选择集合，点按“更多 > 添加预置”。按住 ⌃ 点按缩略图可“重新定义”。收到 `.adjustments` 文件时用“导入”载入。
