---
name: powertoys-rename-metadata
title: "在 PowerRename 中插入日期和照片元数据"
description: "区分文件创建时间与拍摄时间，并引用相机信息。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["PowerRename", "EXIF", "XMP"]
sources:
  - title: "PowerRename · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/powerrename"
---

# 在 PowerRename 中插入日期和照片元数据

区分文件创建时间与拍摄时间，并引用相机信息。

1. 在资源管理器打开**使用 PowerRename 重命名**。选**仅文件名**，开启正则表达式和匹配所有项，搜索 `^(.+)$`。

2. 用**替换为**旁的提示插入创建时间字段。`$YYYY-$MM-$DD_$1` 在创建日期后保留原主名。

3. 拍摄时间需在变量下拉框选择照片元数据选项。用 `$DATE_TAKEN_YYYY` 和 `$DATE_TAKEN_MM` 引用拍摄年份和月份。

![文件创建年份 — $YYYY → 拍摄年份 — $DATE_TAKEN_YYYY → 相机型号 — $CAMERA_MODEL](./assets/diagram.svg)

4. 变量区分大小写。`$DATE_TAKEN_mm` 表示分钟。可用 `$CAMERA_MODEL`、`$ISO` 或 `$WIDTH` 添加机型、感光度或像素宽度。

5. 在预览中定位缺少 EXIF 或 XMP 的文件。保留 `$1` 有助于区分元数据相同的照片。
