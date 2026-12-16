---
name: powertoys-run-files
title: "用 Run 启动程序、文件与 VS Code 工作区"
description: "区分索引文件搜索、应用启动参数和最近打开的开发位置。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["PowerToys Run", "Windows 搜索", "VS Code 工作区"]
sources:
  - title: "PowerToys Run · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/run"
---

# 用 Run 启动程序、文件与 VS Code 工作区

区分索引文件搜索、应用启动参数和最近打开的开发位置。

1. 按 **Alt+Space**。输入 `?` 加文件名调用 Windows 搜索，`. code` 则限定已安装的程序。

2. 在应用或文件上按 **Ctrl+Shift+E** 打开所在文件夹。**Ctrl+C** 复制选中文件或文件夹的路径。

3. 用程序插件时以 `--` 隔开参数，例如 `. Visual Studio Code -- C:\src`。路径含空格时加引号。

![文件 — ? + 名称 → 程序 — . code → VS Code — { + 路径片段](./assets/diagram.svg)

4. 输入 `{` 和路径片段搜索 **Visual Studio Code 工作区**。可匹配先前打开的工作区、远程主机及容器。

5. 按 **Tab** 进入结果操作。对程序按 **Ctrl+Shift+Enter** 可提升权限运行，**Ctrl+Shift+U** 可换用户打开。
