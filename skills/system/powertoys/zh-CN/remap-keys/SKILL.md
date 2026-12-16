---
name: powertoys-remap-keys
title: "在键盘管理器中重映射或交换按键"
description: "替换单个按键，建立双向交换，并处理组合键中的连带影响。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["键盘管理器", "重映射键", "交换按键"]
sources:
  - title: "键盘管理器 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/keyboard-manager"
  - title: "Resources.resw · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/modules/keyboardmanager/KeyboardManagerEditorUI/Strings/en-US/Resources.resw"
---

# 在键盘管理器中重映射或交换按键

替换单个按键，建立双向交换，并处理组合键中的连带影响。

1. 在 **PowerToys 设置 > 键盘管理器** 选择**打开编辑器 > 新建映射**，旧版选择**重映射键**。映射生效期间需启用键盘管理器并保持 PowerToys 运行。

2. 录入触发键，再选择重映射到按键或快捷方式。旧版的对应列为**选择**和**发送内容**。

3. 将 **Caps Lock** 映射为 **Esc** 只改变前者。要互换，另加一行从 **Esc** 到 **Caps Lock**，两行一起保存。

![源按键 — Caps Lock → 输出 — Esc → 反向映射 — Esc → Caps Lock](./assets/diagram.svg)

4. 包含该键的组合键也会改变。若只想修改一个组合，请删除单键映射并用**重映射快捷方式**。

5. 大多数 **Fn** 键不向编辑器发送按键事件。**F1–F24** 可以映射。**Win+L** 和 **Ctrl+Alt+Delete** 由 Windows 保留。
