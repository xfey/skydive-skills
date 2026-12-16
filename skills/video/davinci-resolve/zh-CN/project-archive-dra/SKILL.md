---
name: davinci-resolve-project-archive-dra
title: "项目存档的媒体选项与 .dra 恢复"
description: "为可移植存档选择原片或代理媒体，恢复项目后保留存档目录中的媒体链接。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["项目管理器", "项目存档", ".dra", ".drp", "代理媒体"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 94–95, 215"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=94"
---

# 项目存档的媒体选项与 .dra 恢复

导出项目生成引用外部媒体的 **.drp** 项目文件。导出项目存档生成包含项目数据和所选媒体的 **.dra 目录**。

1. 点击主页图标打开项目管理器。右键点击项目 → `导出项目存档`，选择磁盘位置与存档名。

2. 勾选 `媒体文件` 包含原片，`代理媒体` 添加链接的代理。渲染缓存会增加体积，效果可重建时可不包含缓存。

3. 轻量剪辑可只选代理媒体。片段没有代理时 Resolve 会带上原文件。移动目录前查看导出报告中的离线项。

![恢复项目继续引用迁移后的存档目录内媒体](./assets/diagram.svg)

4. 把**整个** .dra 目录放在最终工作位置。在目标项目管理器空白处右键 → `恢复项目存档`，选择该目录。

5. 恢复将项目加入项目库，媒体仍留在存档目录。仅传代理时，在全分辨率精修前重新链接摄影机原片。
