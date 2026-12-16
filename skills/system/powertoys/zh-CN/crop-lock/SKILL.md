---
name: powertoys-crop-lock
title: "选择裁剪和锁定的实时视图或静态快照"
description: "区分只读实时缩略图、可交互裁剪窗口和静态截图。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["裁剪和锁定", "缩略图", "更改父级"]
sources:
  - title: "裁剪和锁定 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/crop-and-lock"
  - title: "CropAndLockProperties.cs · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/settings-ui/Settings.UI.Library/CropAndLockProperties.cs"
---

# 选择裁剪和锁定的实时视图或静态快照

区分只读实时缩略图、可交互裁剪窗口和静态截图。

1. 启用 **PowerToys 设置 > 裁剪和锁定**。激活源窗口，调用所需模式并在窗口内框选。**Esc** 取消选择。

2. **Win+Ctrl+Shift+T** 创建**缩略图**，内容实时更新，操作仍需在源窗口进行。

3. **Win+Ctrl+Shift+R** 使用**更改父级**模式。裁剪窗口替代源窗口并接受输入，关闭即可还原。

![缩略图 — 实时查看 → 更改父级 — 可操作 → 屏幕截图 — 静态画面](./assets/diagram.svg)

4. 支持**屏幕截图**模式的版本可按 **Win+Ctrl+Shift+S**。源内容变化时，所选画面保持不变。

5. 更改父级后若丢失选项卡或无响应，先退出最大化或全屏状态再裁剪。缩略图对窗口类型的兼容性更好。
