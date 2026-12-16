---
name: photoshop-generator-image-assets
title: "生成器图像资源的命名与导出语法"
description: "把缩放、透明度和 JPEG 品质写进图层名，改稿时自动更新网页切图。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [生成器, 图像资源, PNG32, JPEG, 切图]
sources:
  - title: "在桌面版 Photoshop 中根据图层生成图像资源 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/save-and-export/export-files-to-different-formats/generate-image-assets-from-layers.html"
  - title: "Photoshop 中的图像资源生成器命名语法 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/automate-tasks/automation-settings-and-presets/image-asset-generator-naming-syntax.html"
---

# 生成器图像资源的命名与导出语法

生成器按命名图层或组的边界出图。用英文逗号分隔多份输出，每份可单独指定尺寸、子文件夹、文件名和格式。

1. 在本地保存 PSD。按 **Cmd+G**（Windows **Ctrl+G**）编组，双击组名，输入 `icon@2x.png32, 50% icon.png32`。后缀 `.png32` 保留完整的 Alpha 透明度。
2. 选 `文件 > 自动 > 生成器插件 > 图像资源`。没有子菜单时在 **首选项 > 增效工具** 中勾选 **启用生成器**。
3. JPEG 可用 `hero.jpg8, 50% small/hero.jpg8`。缩放前缀与路径间留空格，斜线指定子文件夹，**8** 表示 **80%** 品质。

![图层组边界，图标组，128 px，64 px](./assets/diagram.svg)

4. 按 **Cmd+S**（Windows **Ctrl+S**），在同级 `-assets` 文件夹查看输出。后缀 `@2x` 只是文件名的一部分，`50%` 才会把宽高各减半。
5. 将空白层命名为 `default 200%` 可设置文档默认缩放比例。各层明确写出的尺寸优先。关闭 **图像资源** 可暂停更新并保留已有文件。

![生成器语法，.png32，.jpg8，50%](./assets/settings.svg)
