---
name: bambu-studio-export-job
title: "切片文件、G-code、发送与打印单盘"
description: "区分可编辑项目、本地机器指令、仅传文件与立即打印。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["预览", "打印单盘", "热床调平", "发送", "发送所有盘", "导出"]
sources:
  - title: "Bambu Lab Wiki · Bambu Studio 快速上手教程"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/studio-quick-start"
  - title: "BambuStudio · MainFrame.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/MainFrame.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 切片文件、G-code、发送与打印单盘

**预览 → 打印单盘**打开所选盘的打印对话框。开始前核对目标打印机、喷嘴、耗材匹配，以及**热床调平**等可用选项。

- 展开操作菜单 → **发送**，把切片任务传至支持的打印机存储，之后再选任务。有**发送所有盘**时可传多盘。

- **文件 → 导出 → 导出单盘切片文件**用 **⌘G**（Windows/Linux 为 **Ctrl+G**）保存 .gcode.3mf 切片包，供兼容设备本地打印。

![发送 · 存储任务 / 打印单盘 · 启动任务](./assets/controls.svg)

- 目标设备接受原始指令时选**导出 G-code**。换机型、喷嘴或板面配置后应从项目重新生成路径。

- 另用**保存项目**保留可编辑 .3mf。离线时把支持的切片格式复制到 microSD 或打印机可移动存储，再从设备选择任务。
