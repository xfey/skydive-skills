---
name: qgis-project-paths
title: "浏览器收藏夹与工程相对路径"
description: "控制移动文件夹或另存工程后定位文件图层的方式。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["收藏夹", "相对", "绝对", "浏览器", "添加到收藏夹"]
sources:
  - title: "QGIS 3.44 · QGIS 配置"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/introduction/qgis_configuration.html#general-properties"
  - title: "QGIS 3.44 · 浏览器面板"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/introduction/browser.html#favorites"
---

# 浏览器收藏夹与工程相对路径

浏览器收藏夹方便定位目录。工程单独记录各图层的源路径。

1. 在 **视图 → 面板 → 浏览器** 中右键目录，选 **添加到收藏夹**。展开收藏项即可加载该位置的文件。

2. 打开 **工程 → 工程属性 → 通用 → 保存路径**。选 **相对** 时，工程目录下的本地文件可记录为 `./data/map.gpkg`。

![工程文件的路径引用](./assets/controls.svg)

3. 一起移动工程和数据即可保留相对位置。**绝对** 保留完整位置，适用于各端路径一致的固定挂载目录。

4. 按 **⌘⇧S**（**Ctrl+Shift+S**）执行 **工程 → 另存为**。保存时 QGIS 根据新工程位置重算相对路径，外部数据集留在原处。
