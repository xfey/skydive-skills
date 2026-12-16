---
name: powertoys-display-profiles
title: "保存与调用 Power Display 显示器配置"
description: "按显示器保存参数，并选择启动或主题切换时的恢复方式。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["Power Display 显示器控制", "配置文件", "色温"]
sources:
  - title: "Power Display 显示器控制 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/power-display"
  - title: "灯光开关 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/light-switch"
---

# 保存与调用 Power Display 显示器配置

按显示器保存参数，并选择启动或主题切换时的恢复方式。

1. 在 **PowerToys 设置 > Power Display > 配置文件** 创建命名配置。勾选需要一起还原的显示器和参数。

2. 保存亮度、对比度、音量和支持的色温值。取消勾选字段可移除该项。编辑时断开连接的屏幕仍会保留原有设置。

3. 启用显示配置文件切换按钮，按 **Win+Ctrl+Shift+P** 从面板应用配置。应用时会先关闭亮度联动，再恢复每个屏幕的亮度。

![配置文件 — 保存参数 → 应用 — 解除亮度联动 → 各显示器 — 恢复独立亮度](./assets/diagram.svg)

4. 拖动手柄排序。设置以管理员身份运行时改用 **… > 上移 / 下移**。排序不影响 Light Switch 的关联。

5. 启动恢复选项可还原亮度与色温。若要随主题切换，可在 **Light Switch** 的应用显示器设置选项下选择已保存的配置文件。
