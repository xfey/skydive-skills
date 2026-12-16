---
name: macos-shortcuts-action-connections
title: "操作连接与中间结果预览"
description: "沿连接线追踪隐式输入，在下一操作转换内容前预览数据。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["显示简介", "快速查看", "输入", "输出"]
sources:
  - title: "操作连接 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apda850ab0e1/7.0/mac/26"
  - title: "测试操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apda75604f37/7.0/mac/26"
  - title: "快捷指令完成 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apda9578f70f/7.0/mac/26"
---

# 操作连接与中间结果预览

沿连接线追踪隐式输入，在下一操作转换内容前预览数据。

1. 按住 Control 键点按已添加操作左上角的图标，选**显示简介**。对照输出类型和下一个操作接受的输入类型。

2. 下方操作使用上方结果时，两张卡片中间有连线。断开可能表示类型不兼容，也可能表示下方操作会自行获取内容。

3. 将**快速查看**拖到连接处并按 `⌘R`。逐项浏览即可区分多个对象和单段多行文本。

![选择照片 — 3 张图像 → 快速查看 — 逐项预览 → 转换图像 — 3 个 JPEG](./assets/diagram.svg)

4. 若接收操作已指定较早的变量，点按记号并选**显示**，将预览移到高亮显示的来源操作之后。

5. 点按 × 移除预览。编辑器仍会在底部显示最终结果。从程序坞运行时，需明确添加显示操作才能预览。
