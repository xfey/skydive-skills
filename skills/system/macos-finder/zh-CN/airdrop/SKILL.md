---
name: macos-finder-airdrop
title: "隔空投送的发现范围与代码"
description: "将所选文件发送到附近的 Apple 设备，并找到接收或代码提示。"
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["隔空投送", "仅限联系人", "隔空投送代码"]
sources:
  - title: "使用隔空投送向附近 Apple 设备发送项目 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mh35868/mac"
  - title: "Mac 键盘快捷键 · Apple 支持"
    url: "https://support.apple.com/zh-cn/102650"
---

# 隔空投送的发现范围与代码

将所选文件发送到附近的 Apple 设备，并找到接收或代码提示。

1. `前往 > 隔空投送`（`⇧⌘R`）显示附近接收者。两台设备都需打开 Wi-Fi 和蓝牙，开始时相距应在 10 米内。

2. 在接收方 Mac 打开`控制中心 > 隔空投送`，选择“仅限联系人”或“所有人”。iPhone 或 iPad 可选“所有人（10 分钟）”临时允许发现。

3. 将所选文件拖到隔空投送窗口中的目标接收者上。也可按住 Control 键点按所选项目，选取`共享 > 隔空投送`。

![发送方 → ⇧⌘R → 接收者 · 接收方 → 接受或获取代码 · 相同 Apple 账户 → 自动接受](./assets/diagram.svg)

4. 若接收方访达已打开隔空投送，在此窗口查找“接受”或“拒绝”，否则查看通知。同一 Apple 账户的设备之间会自动接受。

5. 在 macOS 26.2 及更高版本中，非联系人传输可能要求代码。接收方选择“获取隔空投送代码”，把显示的代码告知发送方输入。

6. 在接收方 Mac 查看“下载”文件夹（`⌥⌘L`）。视项目而定，系统也可能让接收者选取“照片”等 App 或其他存放位置。
