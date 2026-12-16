---
name: powertoys-zoomit-snips
title: "用 ZoomIt 截图、提取文字与滚动截屏"
description: "选择剪贴板或文件输出，并为选区添加本地听写注释。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["ZoomIt", "截图", "滚动截图"]
sources:
  - title: "ZoomIt · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/zoomit"
  - title: "ZoomIt 快捷键 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/sysinternals/downloads/zoomit"
---

# 用 ZoomIt 截图、提取文字与滚动截屏

选择剪贴板或文件输出，并为选区添加本地听写注释。

1. 在 **PowerToys 设置 > ZoomIt** 中配置截图与全景选项。**Ctrl+6** 开始框选并将截图复制到剪贴板。

2. 按 **Ctrl+Shift+6** 将选区保存为文件。可选原尺寸或放大的 PNG、WebP、JPG。启用保存时复制到剪贴板可同时保留一份。

3. **Ctrl+Alt+6** 识别矩形选区内的文字。按 **Ctrl+V** 粘贴到文本框。

![复制图像 — Ctrl + 6 → 复制文字 — Ctrl + Alt + 6 → 滚动截图 — Ctrl + 8](./assets/diagram.svg)

4. 滚动截图用 **Ctrl+8** 启动，选定区域后滚动，再次触发结束。**Ctrl+Shift+8** 用于保存到文件。

5. 启用截图听写后，用 **Ctrl+6** 拖动时保持按住鼠标，按**空格键**并说话。松开鼠标，等待转录完成后同时粘贴图文。
