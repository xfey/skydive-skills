---
name: powertoys-zoomit-demotype
title: "通过文本文件控制 ZoomIt DemoType 输入"
description: "设置演示输入速度，在实时输入过程中切换预设文本片段。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["ZoomIt", "DemoType", "输入速度"]
sources:
  - title: "ZoomIt · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/zoomit"
  - title: "ZoomIt 快捷键 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/sysinternals/downloads/zoomit"
  - title: "ZoomIt DemoType · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/settings-ui/Settings.UI/Strings/en-us/Resources.resw"
---

# 通过文本文件控制 ZoomIt DemoType 输入

设置演示输入速度，在实时输入过程中切换预设文本片段。

1. 打开 **PowerToys 设置 > ZoomIt > DemoType > 输入文件**，选择文本文件。用 `[end]` 分隔片段，`[pause:2]` 暂停两秒，`[enter]` 发送回车键。

2. 自动输入时将 **DemoType 输入速度**设为 10–100。数值越大越快，默认 55。

3. 聚焦目标插入点并按 **Ctrl+7**。DemoType 将文本发送到活动应用，切换焦点会改变接收位置。

![输入文件 — 文本片段 → 启动 — Ctrl + 7 → 上一段 — Ctrl + Shift + 7](./assets/diagram.svg)

4. 启用键入时驱动输入的选项可手动掌握节奏。敲键推进预设文本，片段结尾按**空格键**交还键盘控制权。

5. 按 **Ctrl+Shift+7** 返回上一片段。最后一个片段完成后，文件从开头重新加载。
