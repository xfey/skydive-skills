---
name: powertoys-borders-clipboard
title: "在多台电脑间共享剪贴板与文件"
description: "区分文本共享、单文件传输和跨电脑拖放的限制。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["无边框鼠标", "共享剪贴板", "传输文件"]
sources:
  - title: "无边框鼠标 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/mouse-without-borders"
---

# 在多台电脑间共享剪贴板与文件

区分文本共享、单文件传输和跨电脑拖放的限制。

1. 在已配对的电脑上进入 **PowerToys 设置 > 无边框鼠标**，打开**共享剪贴板**。

2. 用 **Ctrl+C** 复制文本，切换到目标电脑并聚焦文本框，再按 **Ctrl+V**。已连接的电脑组可以使用共享内容。

3. 启用**传输文件**后可通过剪贴板复制单个文件。复制粘贴的大小上限为 100 MB。

![源电脑 — Ctrl + C → 剪贴板文件 — 单个 · ≤100 MB → 目标电脑 — Ctrl + V](./assets/diagram.svg)

4. 拖放仅接受单个本地文件，网络文件不能跨电脑拖放。可将文件夹或多个文件压缩成一个归档文件再传输。

5. 启用**显示剪贴板和网络状态消息**查看传输活动。键盘未随指针切换时，退出源电脑上的全屏远程桌面或虚拟机窗口。
