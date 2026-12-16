---
name: acrobat-image-editing
title: "图像边界与外部编辑"
description: "区分页面摆放、替换图像与外部编辑后回写。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["使用以下程序编辑", "裁切图像", "替换图像", "Photoshop"]
sources:
  - title: "修改图像"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/edit-documents/edit-images-or-objects/modify-image.html"
  - title: "使用外部应用程序编辑图像"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/edit-documents/edit-images-or-objects/edit-outside-acrobat.html"
---

# 图像边界与外部编辑

区分页面摆放、替换图像与外部编辑后回写。

1. 选`编辑`，点图像本身。**裁切图像**的手柄限定可见范围，普通选区的角手柄调整摆放大小。旋转图像仅作用于该对象。

2. 选**替换图像**更换内容，注意新图比例是否适合原框。**排列对象**调整重叠次序，**对齐对象**按选中的对象对齐。

![裁切图像 → 可见区域 · 替换图像 → 新图像内容 · 使用以下程序编辑 → 保存 → 回写 PDF](./assets/image-editing.svg)

3. 像素处理用`调整对象 > 使用以下程序编辑`，选已安装的 Photoshop 等程序。保留打开的临时文档的尺寸和格式，方便原位更新。

4. 在外部程序按 `⌘S`（Windows `Ctrl+S`）后返回 Acrobat。另存为不同文件名不会自动回写。还需保存已更新的 PDF。
