---
name: keynote-powerpoint-html
title: "导出 PowerPoint 供编辑或导出 HTML 供浏览器播放"
description: "选择可编辑的幻灯片文件或保留构件的网页输出，区分转换后可用的内容。"
app: keynote
app_name: "Apple Keynote"
app_version: "15+"
category: office
lang: zh-CN
os: [macos]
tags: ["PowerPoint", "pptx", "HTML", "index.html"]
sources:
  - title: "在 Mac 上的 Keynote 讲演中导出为 PowerPoint 或其他文件格式 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/export-to-powerpoint-or-another-file-format-tana0d19882a/mac"
  - title: "在 Mac 上的 Keynote 讲演中添加 3D 对象 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/tane2b2f4354/mac"
---

# 导出 PowerPoint 供编辑或导出 HTML 供浏览器播放

选择可编辑的幻灯片文件或保留构件的网页输出，区分转换后可用的内容。

1. 选`文件 > 导出为 > PowerPoint` 创建可在 Microsoft PowerPoint 中编辑的 `.pptx` 副本。修改副本不会影响 Keynote 原稿。

2. 原稿有密码时，PowerPoint 副本默认沿用。通过**需要密码才能打开**和**更改密码**单独控制导出副本。

3. 选`文件 > 导出为 > HTML` 保留动画和构件供浏览器播放。保存后用浏览器打开 `index.html`。

![PowerPoint（可编辑的 .pptx），HTML（index.html），构件（浏览器播放）](./assets/diagram.svg)

4. 移动时一并复制整个 HTML 导出目录，使入口页面仍能按相对路径找到资源。

5. 导出为其他格式时三维模型会转为二维图像。保留 `.key` 文件可继续修改旋转角度与内嵌动画设置。
