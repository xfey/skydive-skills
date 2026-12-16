---
name: powertoys-remap-chords
title: "录制键盘管理器的两段式和弦快捷键"
description: "复用同一组修饰键和首个操作键，用第二个操作键区分命令。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["键盘管理器", "和弦", "允许和弦"]
sources:
  - title: "键盘管理器 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/keyboard-manager"
  - title: "Resources.resw · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/modules/keyboardmanager/KeyboardManagerEditorUI/Strings/en-US/Resources.resw"
---

# 录制键盘管理器的两段式和弦快捷键

复用同一组修饰键和首个操作键，用第二个操作键区分命令。

1. 按 **Win+Shift+Q** 选择**新建映射 > 触发器**。旧版可在**键盘管理器 > 重映射快捷方式**中新增一行并选择**编辑**。

2. 在录制框打开**允许和弦**。和弦使用至少一个修饰键，再依次输入两个非修饰键，旧版总计最多五个键。

3. 录入 **Ctrl+Shift+V**，再按 **U**。确认输入栏显示两段后，把输出设为**调高音量**。

![首段 — Ctrl + Shift + V → 第二个操作键 — U 或 D → 操作 — 调高或调低音量](./assets/diagram.svg)

4. 另加一行，首段同为 **Ctrl+Shift+V**，末键用 **D**，输出**调低音量**。显示中的逗号是分段标记。

5. 若编辑器已用首段执行粘贴，可换首段或用**目标应用**限定这两行的范围，再保存两条映射。
