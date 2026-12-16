---
name: acrobat-dynamic-stamps
title: "自定义图章与动态日期图章"
description: "在生成的图章 PDF 中加入计算字段，让每次盖章记录当天日期。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["自定义图章", "动态", "JavaScript", "计算"]
sources:
  - title: "添加或修改图章"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/share-and-review-documents/use-stamps/add-modify-stamps.html"
  - title: "创建自定义图章"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/share-and-review-documents/use-stamps/create-custom-stamps.html"
  - title: "创建自定义动态图章"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/share-and-review-documents/use-stamps/automate-date-time.html"
---

# 自定义图章与动态日期图章

在生成的图章 PDF 中加入计算字段，让每次盖章记录当天日期。

1. 选`所有工具 > 添加图章 > 自定义图章 > 创建`。浏览到图稿，确认预览，**类别**选**动态**并命名。静态图章到此即可使用。

2. 打开 `~/Library/Application Support/Adobe/Acrobat/DC/Stamps`（Windows `%APPDATA%\Adobe\Acrobat\DC\Stamps`）中生成的图章 PDF，按图稿辨认。编辑最初的图片不会更新这个副本。

![图稿 → 图章 PDF · 计算 → 当前日期 · 盖章 → 2026-01-15](./assets/dynamic-stamps.svg)

3. 选`所有工具 > 准备表单 > 创建表单`，在日期区域加**文本字段**。双击后选**计算 > 自定义计算脚本 > 编辑**，输入 `event.value = util.printd("yyyy-mm-dd", new Date())`。

4. 原位保存图章 PDF。回到目标文件，选择自定义图章并单击放置。图章注释记录放置时的值，已有图章不会逐日更新。
