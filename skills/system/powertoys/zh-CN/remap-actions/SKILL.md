---
name: powertoys-remap-actions
title: "用快捷方式发送文本、打开 URI 或启动应用"
description: "按接收方式选择键盘管理器动作，区分输入文本、调用协议和启动程序。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["键盘管理器", "文本", "打开 URI", "启动应用"]
sources:
  - title: "键盘管理器 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/keyboard-manager"
  - title: "Resources.resw · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/modules/keyboardmanager/KeyboardManagerEditorUI/Strings/en-US/Resources.resw"
---

# 用快捷方式发送文本、打开 URI 或启动应用

按接收方式选择键盘管理器动作，区分输入文本、调用协议和启动程序。

1. 按 **Win+Shift+Q** 并选择**新建映射**，录入快捷键再展开操作。打开网址和应用需要组合键。旧版入口是**键盘管理器 > 重映射快捷方式**。

2. 选**插入文本**（旧版为**文本**）并输入 Unicode 字符串。触发时会写入当前输入框。在此填写网址只会插入文本。

3. 选**打开 URL**（旧版为**打开 URI**），填写完整路径或 URI，例如 `ms-settings:display`，即可通过注册的处理程序打开。

![文本 — 插入字符 → 打开 URI — ms-settings:display → 启动应用 — 路径与参数](./assets/diagram.svg)

4. 选择**打开应用**（旧版为**启动应用**）时，将程序路径、参数和工作目录分别填入**应用**、**参数**和**起始位置**。程序路径可展开环境变量。

5. 在已运行时的选项中选择显示已有窗口、启动另一实例或不执行操作。权限选项决定启动身份，**目标应用**限制快捷键触发范围。
