---
name: gws-file-versions
title: "管理 PDF 等上传文件的版本"
description: "保留同一链接上传新文件版本，并长期保留指定的旧版本。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["云端硬盘", "管理版本", "PDF", "永久保留"]
sources:
  - title: "查看活动与文件版本"
    url: "https://support.google.com/drive/answer/2409045?hl=zh-Hans"
  - title: "查看文件中更改的内容"
    url: "https://support.google.com/docs/answer/190843?hl=zh-Hans"
---

# 管理 PDF 等上传文件的版本

**云端硬盘 → 右键点击已上传文件 → 文件信息 → 管理版本**

- 此功能适用于上传的 PDF、图片等非原生文件。Google 文档或表格请在编辑器内点“文件 → 版本记录 → 查看版本记录”。

- 点“上传新版本”，选择本地替换文件并上传。原云端硬盘项目、链接及共享权限保持不变。

- 重新打开“管理版本”，对照上传时间和文件大小。在旧版本旁点“更多 → 下载”，在本地查看。

![PDF v1 → 永久保留 · 上传 v2 → 链接不变 · 恢复 v1 → 作为 v3 上传](./assets/diagram.svg)

- 旧版本在 30 天后或已有 100 个更新版本时可能被清除。需要保留的版本可点“更多 → 永久保留”。

- 长期保留的版本占用存储空间。移除旧版本会删除该次修订，需要副本时应先下载。

- 要把旧内容变为当前版本，先下载旧版，再用“上传新版本”传回。单独上传可能新建另一个云端硬盘项目。
