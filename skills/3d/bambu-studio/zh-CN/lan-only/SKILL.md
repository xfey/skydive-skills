---
name: bambu-studio-lan-only
title: "仅局域网连接与存储介质"
description: "通过局域网发现或访问码连接，区分本地传输与云端任务。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["仅局域网模式", "访问码", "设备", "通过访问码绑定", "连接", "存储介质"]
sources:
  - title: "Bambu Lab Wiki · 如何在Bambu Lab打印机上使用局域网模式"
    url: "https://wiki.bambulab.com/zh/knowledge-sharing/enable-lan-mode"
  - title: "Bambu Lab Wiki · 远程控制和监控打印机"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/remote-control"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 仅局域网连接与存储介质

在支持的打印机网络设置中打开**仅局域网模式**。查看打印机显示的本地 IP 和**访问码**，用于配对。

- Studio 打开**设备**，在同一局域网展开打印机列表。选已发现的打印机，按提示输入当前访问码。

- 可达但未发现时选**通过访问码绑定**，输入打印机 IP 和访问码，点**连接**。IP 改变后可能需重新填写。

![局域网发现 / IP + 访问码](./assets/controls.svg)

- 在打印对话框选已配对设备。仅局域网模式在本地网络传输，云端历史与 Handy 远程控制可能不可用。

- **设备 → 存储介质**能否浏览取决于固件和网络模式。无法浏览时，可导出切片文件，借助支持的可移动存储本地打印。
