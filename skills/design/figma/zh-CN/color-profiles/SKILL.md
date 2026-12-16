---
name: figma-color-profiles
title: "色彩配置的指定、转换与导出覆盖"
description: "区分文件级色值与外观转换，单独控制 sRGB 和 Display P3 导出配置。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [色彩管理, Display P3, sRGB, 导出设置]
sources:
  - title: "Manage color profiles in design files"
    url: "https://help.figma.com/hc/en-us/articles/360039825114-Manage-color-profiles-in-design-files"
  - title: "Export formats and settings for static designs"
    url: "https://help.figma.com/hc/en-us/articles/13402894554519-Export-formats-and-settings-for-static-designs"
  - title: "Export static designs from Figma"
    url: "https://help.figma.com/hc/en-us/articles/360040028114-Export-static-designs-from-Figma"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 色彩配置的指定、转换与导出覆盖

如果只有交付图片需要 sRGB，直接改导出设置即可。文件级色彩调整会影响所有协作者。

- 文件名称菜单中的 **File color profile** 显示当前配置。选中图层后用 **Export → +** 添加独立输出配置。

- **Export settings → Color profile → Same as file** 沿用文件配置。选 **sRGB** 或 **Display P3** 可仅覆盖该项导出。用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Export** 核对已配置的导出项。

- 同时输出两种配置时分别添加导出行，设置不同 **Suffix**。用 **File → Export** 或 **Cmd+Shift+E**（Windows **Ctrl+Shift+E**）批量输出。

![分别输出两种配置，源文件仍是 Display P3](./assets/color-profiles.svg)

- 若整份文件都要改，选 **File color profile → Change to sRGB**。必须保留十六进制数值时选 **Keep color values (Assign)**，视觉颜色可能变化。

- 要尽量维持观感，选 **Keep appearance (Convert)**。sRGB 色域更小，部分颜色会有差异。颜色样式和变量的数值不会随转换改变，需单独核对关联色块。
