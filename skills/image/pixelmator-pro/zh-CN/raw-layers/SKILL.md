---
name: pixelmator-pro-raw-layers
title: "RAW 图层、重新处理与原片导出"
description: "保留感光元件数据，调整影调或撤回对像素的直接修改。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["RAW", "重新处理 RAW", "16 位"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中处理 RAW 文件"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix260d78823/mac"
  - title: "关于 Mac 版 Pixelmator Pro 中的颜色管理"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix91010c515/mac"
  - title: "Mac 版 Pixelmator Pro 中的键盘快捷键和手势"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix71a3304c4/mac"
  - title: "在 Mac 版 Pixelmator Pro 中导出照片、视频和文稿"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pixa7f02d291/mac"
---

# RAW 图层、重新处理与原片导出

1. 按 `⌘O` 打开受支持的 RAW，或按 `⇧⌘V` 从访达插入。通过“图层”中的 RAW 标记确认图层类型。

2. 即使文稿是 8 位，RAW 层仍以 16 位显示和处理。其他图层与最终输出仍取决于文稿和导出设置。

3. 选中 RAW 层按 `A`。先设白平衡与曝光，再调高亮和阴影，利用原始数据中的明暗细节。

![感光原始数据 / 可编辑调色 / 渲染副本](./assets/diagram.svg)

4. 直接改写像素后，按住 ⌃ 点按 RAW 层，选“重新处理 RAW”从源数据恢复。需要保留手绘修改时先复制图层。

5. 按住 ⌃ 点按图层并选“导出 RAW”，以原相机格式写出未经调整的文件。在“保存为”中命名。

6. 要输出包含调整的 TIFF 等文件，用“文件 > 导出”（⌘E）。另存 Pixelmator Pro 文稿以保留图层和控制项。
