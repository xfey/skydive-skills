---
name: premiere-pro-keyboard-shortcut-presets
title: "键盘快捷键：命令搜索、面板范围与预设"
description: "查找命令，解决面板焦点导致的快捷键冲突，迁移自定义键位。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["键盘快捷键", "命令搜索", "快捷键冲突", ".kys"]
sources:
  - title: "在 Premiere 中自定义键盘快捷键"
    url: "https://helpx.adobe.com/cn/premiere/desktop/get-started/keyboard-shortcuts/customize-keyboard-shortcuts.html"
  - title: "Premiere 中的键盘快捷键"
    url: "https://helpx.adobe.com/cn/premiere/desktop/get-started/keyboard-shortcuts/about-keyboard-shortcuts.html"
  - title: "在 Premiere 中跨计算机复制键盘快捷键"
    url: "https://helpx.adobe.com/cn/premiere/desktop/get-started/keyboard-shortcuts/copy-keyboard-shortcuts-from-one-computer-to-another.html"
  - title: "在 Premiere 中分配多个键盘快捷键"
    url: "https://helpx.adobe.com/cn/premiere/desktop/get-started/keyboard-shortcuts/assign-multiple-keyboard-shortcuts-to-a-command.html"
---

# 键盘快捷键：命令搜索、面板范围与预设

应用程序快捷键跨面板生效。面板获得焦点后，其专用快捷键可优先执行。

1. 按 **Option+Cmd+K**（Windows **Ctrl+Alt+K**），或选 **Premiere > 键盘快捷键**（Windows **编辑 > 键盘快捷键**）。选择起始预设。

2. 在**命令**选择**应用程序**或指定面板。按名称搜索，按住修饰键查看可视键盘。紫色表示应用程序快捷键，绿色表示面板快捷键，双色表示两者均有分配。

3. 点快捷键栏并按下组合键。在现有键位旁的空白处单击可追加备选键。**清除**移除选中的键位。

![按面板焦点解析快捷键](./assets/controls.svg)

4. 查看冲突提示。同一范围内的两个命令会直接冲突，面板覆盖仅在该面板生效。用**撤销**恢复先前分配。

5. 选**另存为**，命名并保存。从**文稿/Adobe/Premiere Pro/[版本]/Profile-[用户]/Mac/**（Windows 为 **Win** 子文件夹）复制 .kys 到对应配置目录。
