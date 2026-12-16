---
name: indesign-metadata-captions
title: "用元数据生成活动题注与静态题注"
description: "让题注跟随相邻图像的元数据，或生成可编辑、可换行的文字。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["题注", "题注设置", "元数据题注", "活动题注"]
sources:
  - title: "创建图像题注"
    url: "https://helpx.adobe.com/cn/indesign/desktop/indexes-and-references/references-and-bookmarks/create-image-captions.html"
  - title: "创建和管理文本变量"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-and-manage-text/conditional-and-variable-text/create-manage-text-variables.html"
---

# 用元数据生成活动题注与静态题注

活动题注包含元数据变量。静态题注把字段当前值写成普通文字。

1. **设置**　打开 `对象 > 题注 > 题注设置`，选择说明或文件名等元数据字段。前置文本和后置文本可在字段两侧添加固定文字。

2. **定位**　指定对齐、位移、段落样式和图层。开启将题注与图像组合，移动时二者保持关联。

![活动题注 · 新元数据更新变量 · 静态题注 · 原有文字仍可编辑](./assets/metadata-captions.svg)

3. **活动**　选择图像框架，执行 `对象 > 题注 > 生成活动题注`。题注应与图像相邻或编组。无法解析时查看原图元数据及框架关系。

4. **静态**　活动变量内部不能换行。需要多行编辑时选生成静态题注，或通过 `文字 > 文本变量 > 将变量转换为文本` 转换已有变量。以后更换图像时该文字保持原值。
