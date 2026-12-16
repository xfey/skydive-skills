---
name: indesign-display-performance
title: "显示性能与图像分辨率"
description: "区分代理预览、对象级显示设置与置入图像的有效分辨率。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["显示性能", "高质量显示", "有效 PPI"]
sources:
  - title: "图形显得像素化、模糊或颗粒感明显"
    url: "https://helpx.adobe.com/cn/indesign/desktop/troubleshoot/file-and-output-issues/pixelated-graphics.html"
  - title: "更改透明度显示设置"
    url: "https://helpx.adobe.com/cn/indesign/desktop/apply-color/advanced-color-techniques/change-transparency-display-settings.html"
  - title: "键盘快捷键"
    url: "https://helpx.adobe.com/cn/indesign/using/default-keyboard-shortcuts.html"
---

# 显示性能与图像分辨率

即使链接原图的像素充足，显示设置也可能使预览显得粗糙。

1. **视图**　打开 `视图 > 显示性能`。快速显示用灰块替代图像，典型显示用代理图，高质量显示呈现更多细节。`⌘⌥⇧Z`（`Ctrl+Alt+Shift+Z`）切换快速与高质量显示。

2. **单个框架**　在同一子菜单允许对象级显示设置。选框架，进入 `对象 > 显示性能`，选用视图设置可让对象重新跟随文档。

![典型显示 · 代理图预览 · 高质量显示 · 有效 PPI 不变](./assets/display-performance.svg)

3. **默认值**　在 `InDesign > 首选项 > 显示性能`（Windows 为 `编辑 > 首选项`）设默认视图，决定是否保留对象级显示设置。调整视图设置可改变各档的透明度和图形显示方式。

4. **源图细节**　在 `窗口 > 链接` 展开链接信息。300 ppi 原图等比放大到 200% 后有效分辨率为 150 ppi，切换视图无法增加像素。
