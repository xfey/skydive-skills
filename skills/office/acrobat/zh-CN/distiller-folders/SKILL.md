---
name: acrobat-distiller-folders
title: "Distiller 监视文件夹与转换预设"
description: "为 PostScript 输入目录关联独立的 PDF 设置，控制转换队列和输出位置。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["Acrobat Distiller", "监视文件夹", "PostScript", "joboptions"]
sources:
  - title: "在 Acrobat Pro 中创建监视文件夹"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/create-documents/explore-advanced-conversion-settings/set-watched-folders.html"
  - title: "使用 Acrobat Distiller 创建 PDF"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/create-documents/explore-advanced-conversion-settings/manage-conversion-queue.html"
  - title: "Adobe PDF 预设概述"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/create-documents/explore-advanced-conversion-settings/pdf-presets-overview.html"
---

# Distiller 监视文件夹与转换预设

为 PostScript 输入目录关联独立的 PDF 设置，控制转换队列和输出位置。

1. 在**应用程序 > Adobe Acrobat**打开 Acrobat Distiller（Windows 在开始菜单搜索 **Acrobat Distiller**）。选`设置 > 监视文件夹 > 添加文件夹`。Distiller 在所选目录下创建 **In** 和 **Out**。

2. 选文件夹，点**编辑设置**配置压缩、字体嵌入及颜色。参数保存为 `folder.joboptions`。**加载设置**可为该目录套用现有预设。不同输出要求用不同目录。

![In → PostScript 文件 · 预设 → folder.joboptions · Out → 生成的 PDF](./assets/distiller-folders.svg)

3. 用**编辑安全性**或**清除安全设置**管理目录专属保护。保持 Distiller 运行，把 PostScript 文件放入 **In**，生成的 PDF 进入 **Out**。已有 PDF 可用 Acrobat 动作继续处理。

4. 用**暂停**与**继续**控制队列，选定作业可点**取消作业**。双击已完成的条目打开 PDF。**移除文件夹**只停止监视，两个子目录及设置文件仍保留。
