---
name: capture-one-cull-focus
title: "筛选视图、人脸对焦与 RAW 对焦蒙版"
description: "筛选时读取内嵌预览，精细判断焦点需回到主查看器查看 RAW。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["筛选", "分组概览", "人脸对焦", "对焦蒙版", "Cull", "Group Overview", "Face Focus", "Focus Mask"]
sources:
  - title: "Culling images"
    url: "https://support.captureone.com/hc/en-us/articles/7185822431645-Culling-images"
  - title: "The Focus Mask"
    url: "https://support.captureone.com/hc/en-us/articles/360002473597-The-Focus-Mask"
  - title: "Focus Tool (AI Snap to Eye)"
    url: "https://support.captureone.com/hc/en-us/articles/360002477058-Focus-Tool-AI-Snap-to-Eye"
  - title: "Capture One Preferences/Settings: The Focus tab"
    url: "https://support.captureone.com/hc/en-us/articles/360002487898-Capture-One-Preferences-Settings-The-Focus-tab"
  - title: "Editing keyboard shortcuts"
    url: "https://support.captureone.com/hc/en-us/articles/360002494558-Editing-keyboard-shortcuts"
---

# 筛选视图、人脸对焦与 RAW 对焦蒙版

筛选时读取内嵌预览，精细判断焦点需回到主查看器查看 RAW。

1. 打开**导入**或点工具栏的**筛选**。在网格中启用**分组概览**，提高相似度可拆分宽泛的分组。仅导入窗口可勾选待导入文件。

2. 切到查看器并开启**人脸对焦**（16.2 起）。在其设置中选 **50%、100%、200%、限于眼睛**或**限于面部**。

![分组概览 (相似度越高，组内越少) · 人脸对焦 (放大对比人脸) · 对焦蒙版 (阈值越高，标记越少)](./assets/controls.svg)

3. 回到主窗口，对 RAW 变体开启**查看 > 对焦蒙版**。在**设置 > 对焦**把**阈值**提高到 250 以上可减少标记。噪点和分辨率都会影响判断。

4. 用**细化 > 对焦**按 100% 查看。16.3 起，**对焦区域 > 以眼睛为中心**跟随最近的眼睛，选**无**保留上次位置。若用 **⌘F**（Windows **Ctrl+F**）切换蒙版，先到**编辑 > 编辑键盘快捷键**查看当前分配，再按需改键。
