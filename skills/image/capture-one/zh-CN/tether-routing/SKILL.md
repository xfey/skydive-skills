---
name: capture-one-tether-routing
title: "联机相机控制、拍摄文件夹与命名"
description: "先设置拍摄目录，再把文件夹名用于命名。切换文件夹时两者即可联动。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["联机拍摄", "相机设置", "下一个拍摄位置", "下一个拍摄命名", "Tether", "Camera Controls", "Camera Settings", "Next Capture Location", "Next Capture Naming"]
sources:
  - title: "Tool Tabs: Tether"
    url: "https://support.captureone.com/hc/en-us/articles/7618979247389-Tool-Tabs-Tether"
  - title: "Changing location for storing captured images"
    url: "https://support.captureone.com/hc/en-us/articles/360002554438-Changing-location-for-storing-captured-images"
  - title: "Naming images when capturing"
    url: "https://support.captureone.com/hc/en-us/articles/360002550337-Naming-images-when-capturing"
  - title: "Tokens and their definitions"
    url: "https://support.captureone.com/hc/en-us/articles/360002578618-Tokens-and-their-definitions"
  - title: "Capture One 16.9.1 发行说明"
    url: "https://support.captureone.com/hc/zh-cn/articles/40617282859677"
---

# 联机相机控制、拍摄文件夹与命名

先设置拍摄目录，再把文件夹名用于命名。切换文件夹时两者即可联动。

1. 用**文件 > 新建会话**建立会话。连接支持的机身，在**联机拍摄 > 相机**选中它，设置感光度、快门和光圈。**相机设置**列出机身开放的其他选项。

2. 在**下一个拍摄位置**点**选择文件夹**。在 Capture 下建子文件夹并**设为拍摄文件夹**。可通过目标列表切回之前的位置。

![相机 (ISO · 光圈 · 快门) · 位置 (Capture → A) · 命名 (A_0001 → A_0002)](./assets/controls.svg)

3. 在**下一个拍摄命名 > 格式 > …**插入 **[目标文件夹名称]_[四位计数器]**，下划线手动输入。名称栏的内容仅在使用对应令牌时生效。

4. 点圆形**拍摄**按钮。改目标只影响后续文件。把旧位置加入**库 > 会话收藏夹**便于切回。
