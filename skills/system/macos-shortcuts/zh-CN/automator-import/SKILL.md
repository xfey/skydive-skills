---
name: macos-shortcuts-automator-import
title: "导入并检查“自动操作”工作流程"
description: "转换 .workflow 文件，定位需用原生操作替换的步骤。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["自动操作", "打开方式", "显示简介"]
sources:
  - title: "导入快捷指令 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd02bffbaac/7.0/mac/26"
  - title: "操作连接 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apda850ab0e1/7.0/mac/26"
  - title: "测试操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apda75604f37/7.0/mac/26"
---

# 导入并检查“自动操作”工作流程

转换 .workflow 文件，定位需用原生操作替换的步骤。

1. 在“访达”中按住 Control 键点按 `.workflow` 文件，选`打开方式 > 快捷指令`。即使默认用“自动操作”打开，也能明确指定转换程序。

2. 也可将工作流程拖到“快捷指令”主窗口或其程序坞图标上。转换成功后，精选集中会新增快捷指令。

3. 若提醒列出不支持的操作，在“自动操作”中定位该步骤。在快捷指令操作库中按动词或 App 搜索对应操作。

![自动操作 — .workflow → 打开方式 — 快捷指令 → 显示简介 — 输入与输出](./assets/diagram.svg)

4. 连按转换后的快捷指令。在连接有变化的地方，按住 Control 键点按操作图标并选**显示简介**，对照接受的类型。

5. 若原先是“访达”服务，打开**详细信息**，启用**作为快速操作使用**，检查**访达**和可接受的文件类型，再对所选项目调用。
