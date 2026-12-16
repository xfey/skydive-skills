---
name: libreoffice-extensions
title: "扩展的安装范围与更新"
description: "管理 OXT 扩展包，区分个人、共享和内置扩展。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice", "扩展", "OXT", "更新"]
sources:
  - title: "扩展管理器"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/packagemanager.html"
  - title: "配置 LibreOffice"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/guide/configure_overview.html"
---

# 扩展的安装范围与更新

打开`工具 > 扩展`。26.2 可按 `⌘⌥E`（`Ctrl+Alt+E`）。展开条目查看版本和可用操作。

1. 用**添加**选择 `.oxt` 文件。如有提示，可选当前用户或所有用户。共享安装需要写入权限。

2. 按安装范围筛选。内置组件可用的操作可能少于用户自行安装的扩展。

![添加 · 范围 · 禁用](./assets/extensions.svg)

3. 在管理器中检查更新，选定要更新的扩展，查看依赖项和许可提示。

4. 禁用会暂停扩展命令并保留包，移除则会卸载。如提示重启，请重新启动应用。
