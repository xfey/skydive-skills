---
name: raycast-hyper-key
title: "把大写锁定键改成 Hyper Key"
description: "设定组合键包含哪些修饰键、单击行为以及各组合键触发的命令。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Hyper Key", "Caps Lock", "Include Shift", "Quick Press", "启动器"]
sources:
  - title: "Hyper Key · Raycast Manual"
    url: "https://manual.raycast.com/hyper-key"
  - title: "Command Aliases & Hotkeys · Raycast Manual"
    url: "https://manual.raycast.com/command-aliases-and-hotkeys"
---

# 把大写锁定键改成 Hyper Key

设定组合键包含哪些修饰键、单击行为以及各组合键触发的命令。

1. 在 Raycast 按 `⌘,`，进入 **Keyboard → Hyper Key**，选择 **Caps Lock** 作为触发键。

2. Mac 上按住 Hyper 默认相当于 `⌃⌥⌘`。打开 **Include Shift** 后变为 `⌃⌥⇧⌘`，Raycast 用 `✦` 表示 Hyper。

3. 在 **Quick Press** 选择 **Trigger Escape** 可让单击等同于 Esc。**Does Nothing** 忽略单击，**Trigger** 保留大小写切换。

![Caps Lock → 按住相当于 ⌃⌥⌘ · Include Shift → 按住相当于 ⌃⌥⇧⌘ · Quick Press → 可设成轻按一次触发 Esc](./assets/diagram.svg)

4. 在主搜索选中 **Left Half**，按 `⌘K` 进入 **Configure Command → Set Hotkey**，按住 Caps Lock 再按 `H`，录成 `✦H`。

5. 若按键无效，点 **Settings → Keyboard** 的绿点打开 **Hyper Key Diagnostic**，确认 macOS「修饰键」中 Caps Lock 仍映射到自身。

6. **Secure Input Compatibility** 允许在安全输入期间使用 Raycast 的 Hyper 组合键，启用后会占用右侧 Control 键。
