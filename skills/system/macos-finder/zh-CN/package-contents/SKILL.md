---
name: macos-finder-package-contents
title: "显示包内容与隐藏的扩展名"
description: "像浏览目录一样检查 App 包，区分文件名显示方式与项目类型。"
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["显示包内容", "应用程序包", "隐藏扩展名"]
sources:
  - title: "显示或隐藏文件扩展名 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mchlp2304/26/mac/26"
  - title: "在 Mac 上使用访达 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mchlp2605/mac"
---

# 显示包内容与隐藏的扩展名

像浏览目录一样检查 App 包，区分文件名显示方式与项目类型。

1. 在访达按住 Control 键点按应用程序，选取“显示包内容”，即可浏览平时显示为单个项目的程序包目录。

2. 访达识别的 `.bundle` 项目和部分文稿包也会提供此命令。ZIP 等单个文件使用其他结构。

3. 在常见 `.app` 中打开 `Contents`。选中 `Info.plist` 查看包元数据，或进入 `Resources` 查找图标和本地化的 `.lproj` 文件夹。不同包的布局可能不同。

![示例.app → 程序包 · Contents → Info.plist · Contents › Resources → 图标 · .lproj](./assets/diagram.svg)

4. 按空格键预览受支持的资源。若需编辑，先将资源拷贝到外部。改动包内文件可能使 App 签名失效或损坏文稿。

5. 要核对后缀，选中外层项目，打开`⌘I > 名称与扩展名`。如可用，取消“隐藏扩展名”。更改后缀无法转换文件数据。

6. `访达 > 设置 > 高级 > 显示所有文件扩展名` 会覆盖大多数单项隐藏设置。后缀仍隐藏时，可用简介中的“种类”辨别程序包。
