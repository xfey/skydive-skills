---
name: powertoys-zoomit-break
title: "控制 ZoomIt 休息计时器"
description: "调整倒计时、显示超时长度，并在最小化后继续计时。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["ZoomIt", "休息计时器", "倒计时"]
sources:
  - title: "ZoomIt · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/zoomit"
  - title: "ZoomIt 快捷键 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/sysinternals/downloads/zoomit"
---

# 控制 ZoomIt 休息计时器

调整倒计时、显示超时长度，并在最小化后继续计时。

1. 打开 **PowerToys 设置 > ZoomIt > 休息**，设置计时分钟数，并决定到期后是否显示已超出的时间。

2. 将计时器不透明度设为 10%–100% 并选择位置。背景可选淡化桌面或缩放到屏幕大小的图片。

3. 按 **Ctrl+3** 启动。用 **Ctrl+滚轮** 或方向键调整剩余时间。

![启动 — Ctrl + 3 → 最小化 — Alt + Tab → 恢复 — 托盘图标](./assets/diagram.svg)

4. 按 **Alt+Tab** 最小化，计时继续。左键单击 ZoomIt 托盘图标可恢复计时器。

5. 启用到期播放声音后可浏览选择提示音文件。若启用休息期间锁定工作站，返回时需重新登录。
