---
name: powertoys-remap-app
title: "按进程限定键盘管理器快捷方式"
description: "根据前台可执行文件应用映射，并区分是否允许附加修饰键。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["键盘管理器", "目标应用", "精确匹配"]
sources:
  - title: "键盘管理器 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/keyboard-manager"
  - title: "Resources.resw · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/modules/keyboardmanager/KeyboardManagerEditorUI/Strings/en-US/Resources.resw"
---

# 按进程限定键盘管理器快捷方式

根据前台可执行文件应用映射，并区分是否允许附加修饰键。

1. 选择 **PowerToys 设置 > 键盘管理器 > 打开编辑器 > 新建映射**。旧版选**重映射快捷方式**。

2. 录入以 **Ctrl**、**Alt**、**Shift** 或 **Win** 开头、以操作键结束的源组合。旧版普通快捷方式最多四个键。

3. 例如在 Outlook 中把 **Ctrl+F** 映射到 **Ctrl+E**。启用仅应用于指定应用的选项。应用名称填进程名 `outlook.exe`，旧版**目标应用**可填写 `outlook`。

![输入 — Ctrl + F → 目标进程 — outlook → 发送 — Ctrl + E](./assets/diagram.svg)

4. 按 **Ctrl+Shift+Esc** 打开任务管理器，在**详细信息**查看可执行文件名。关闭针对特定应用的设置后快捷方式全局生效。

5. 发送单键时可选择**精确匹配**，排除同时按住其他键的情况。目标应用已提升权限时，PowerToys 也需提升权限。
