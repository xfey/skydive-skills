---
name: cinema-4d-asset-dependencies
title: "资产浏览器、丢失路径与项目打包"
description: "在数据库中查找可复用资产，并收集当前场景实际引用的外部文件。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["项目资产检查器", "资产浏览器", "重新链接资产", "项目文件夹"]
sources:
  - title: "Cinema 4D 2026 · The Asset Browser"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/79839.html"
  - title: "Cinema 4D 2026 · The Project Asset Inspector"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/68600.html"
  - title: "Cinema 4D 2026 · Cinema 4D (Save Project) · Save Project Including Assets"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FC4DEXPORT-FC4DEXPORTFILTER_EXPORT_SAVEPROJECTWITHASSETS.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 资产浏览器、丢失路径与项目打包

在数据库中查找可复用资产，并收集当前场景实际引用的外部文件。

- 用 **⇧C → 资产浏览器**，按数据库、类别和类型缩小搜索范围。将材质拖到目标，或将对象插入当前工程。

- 按 **⇧C** 搜索**项目资产检查器**，按状态排序。红叉表示路径失效。结合场景元素与参数路径区分同名文件。

![资产浏览器 (数据库) → 重新链接资产 (路径 → 文件) → 项目文件夹 (.c4d + tex)](./assets/controls.svg)

- 选中缺失条目，执行**资产 → 重新链接资产**，指定所在目录。使用相对路径的贴图可随工程的 tex 文件夹迁移。

- 在新目录执行**文件 → 保存工程（包含资源）**。在保存选项中将文件资产复制到纹理文件夹 tex。丢失的文件需先重新链接才能收集。
