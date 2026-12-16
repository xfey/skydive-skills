---
name: pages-mac-automation
title: "在脚本编辑器与快捷指令中调用 Pages 文稿"
description: "查阅本机可用的自动化命令，在 Mac 快捷指令中传递 Pages 文稿。"
app: pages
app_name: "Apple Pages"
app_version: "15+"
category: office
lang: zh-CN
os: [macos]
tags: ["AppleScript", "脚本编辑器", "快捷指令", "脚本词典"]
sources:
  - title: "在 Mac 上的“脚本编辑器”中查看 App 的脚本词典 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/script-editor/scpedt1126/8.0/mac/15"
  - title: "在 Mac 上创建自定义快捷指令 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd84c576f8c/8.0/mac/15"
  - title: "Mac 上 Pages 文稿中的文字处理文稿和页面布局文稿介绍 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/pages/tan6129a1862/15.4/mac/1.0"
---

# 在脚本编辑器与快捷指令中调用 Pages 文稿

查阅本机可用的自动化命令，在 Mac 快捷指令中传递 Pages 文稿。

1. 在“脚本编辑器”中选取`窗口 > 资源库`，连按 Pages 文稿，将“语言”设为 AppleScript。若列表中没有它，用加号添加。点按套件查看命令、类和参数。

2. 打开 Pages 文稿文件，新建脚本并输入 `tell application "Pages" to get name of front document`。按 ⌘R 运行。返回值为最前面文稿的名称，可据此判断命令所指的文件。

3. 提取文字前查看 `document` 和 `body text`。页面布局使用文本框，仅读取正文会漏掉其中内容。边栏可见的控制未必有对应的脚本命令。

![脚本编辑器（Pages 脚本词典），AppleScript（最前面的文稿），快捷指令（操作输出）](./assets/diagram.svg)

4. 在“快捷指令”中点按加号，搜索 Pages 文稿操作。若按文件调用，可依次添加“选择文件”和“打开文件”，将 App 设为 Pages 文稿。使用第一步返回的文件作为输入。

5. 若需调用词典命令，可添加本机提供的“运行 AppleScript”操作。在预设处理程序中读取 `input`，用返回值向下一操作传递结果。点按编辑器中的运行按钮查看输出。
