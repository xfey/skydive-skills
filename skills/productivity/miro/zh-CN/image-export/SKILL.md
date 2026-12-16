---
name: miro-image-export
title: "图片裁区、高分辨率 JPG 与 SVG 导出"
description: "分别控制裁切范围和输出分辨率，避免把压缩位图当作可无限放大的矢量图。"
app: miro
app_name: "Miro"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["高分辨率", "选择裁区", "位图像素", "矢量路径"]
sources:
  - title: "How to export your board"
    url: "https://help.miro.com/hc/en-us/articles/360017572754-How-to-export-your-board"
  - title: "Toolbars"
    url: "https://help.miro.com/hc/en-us/articles/360017730553-Toolbars"
  - title: "How to allow or restrict copying and exporting boards and content"
    url: "https://help.miro.com/hc/en-us/articles/360018350399-How-to-allow-or-restrict-copying-and-exporting-boards-and-content"
---

# 图片裁区、高分辨率 JPG 与 SVG 导出

分别控制裁切范围和输出分辨率，避免把压缩位图当作可无限放大的矢量图。

1. 打开 `Main menu → Board → Export → Save as image`。拖动选框圈定导出区域，收紧空白边距让内容占满画面。

2. 固定裁区可选画框 → `… → Export as image`。要完整覆盖选区，可先选 `… → Create frame` 再导出该画框。

3. JPG 可按方案选择 `Small`、`Medium` 或 `Large`。裁区相同时，更大规格保留更多栅格细节。免费团队仅支持低分辨率。

![选择裁区 · 位图像素 · 矢量路径](./assets/diagram.svg)

4. 若有 `Vector`，可选 SVG 或 PDF。原生路径与文字可清晰缩放。上传的截图仍是位图，改用矢量容器不会增加细节。

5. 点 `Export` 后在浏览器下载目录查找。导出操作不可用时，所有者可到 `Share → Sharing settings → Who can copy board content` 查看限制。
