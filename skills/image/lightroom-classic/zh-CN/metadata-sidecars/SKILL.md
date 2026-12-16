---
name: lightroom-classic-metadata-sidecars
title: "元数据预设与 XMP、ACR 附属文件"
description: "元数据预设批量写入所选字段，文件读写命令在目录和磁盘间传递设置。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["元数据", "XMP", "ACR", "IPTC"]
sources:
  - title: "Lightroom Classic 中的元数据基本知识和操作"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/organize-photos-in-lightroom-classic/metadata-basics-actions.html"
  - title: "将元数据保存到外部附属文件"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/organize-photos-in-lightroom-classic/create-xmp-acr-files.html"
  - title: "Lightroom Classic 中的高级元数据操作"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/organize-photos-in-lightroom-classic/advanced-metadata-actions.html"
---

# 元数据预设与 XMP、ACR 附属文件

打开**图库**右侧**元数据 > 预设 > 编辑预设**。只填写并勾选共用的 IPTC 字段。勾选空字段可能清掉已有值。

1. 在网格中多选后应用预设。也可用**元数据 > 同步元数据**把当前照片的指定字段复制给其余照片。
2. 按 **Cmd+S**（Windows **Ctrl+S**）执行**元数据 > 将元数据保存到文件**。专有 Raw 旁会生成 XMP，DNG、JPEG 和 TIFF 可内嵌元数据。

![目录 · XMP · IPTC · ACR · AI 编辑](./assets/controls.svg)

3. 在 **Lightroom Classic**（Windows **编辑**）**> 目录设置 > 元数据**勾选**自动将更改写入 XMP**。自 15.0 起，复杂编辑还可能生成 **.acr**，需与原片和 XMP 一起保存。
4. **元数据 > 从文件中读取元数据**方向相反，会覆盖目录中的对应值。收藏夹成员和虚拟副本仍依赖目录。
