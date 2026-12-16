---
name: blender-asset-library-packaging
title: "资产浏览器的目录、资源打包与导入方式"
description: "用目录标识关联分类路径，按源文件更新与本地复用需求选择导入方式。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["资产浏览器", "资产目录", "打包资源", "关联", "追加"]
sources:
  - title: "Blender 4.5 · 资产浏览器"
    url: "https://docs.blender.org/manual/zh-hans/4.5/editors/asset_browser.html"
  - title: "Blender 4.5 · 资产目录"
    url: "https://docs.blender.org/manual/zh-hans/4.5/files/asset_libraries/catalogs.html"
  - title: "Blender 4.5 · 打包数据"
    url: "https://docs.blender.org/manual/zh-hans/4.5/files/blend/packed_data.html"
  - title: "Blender 4.5 · 文件路径"
    url: "https://docs.blender.org/manual/zh-hans/4.5/editors/preferences/file_paths.html"
---

# 资产浏览器的目录、资源打包与导入方式

库根目录决定扫描范围。资产目录可跨工程分类，层级与磁盘文件夹相互独立。

- 打开`编辑 → 偏好设置 → 文件路径 → 资产库`，点 **+** 添加存放源工程的目录。

- 在大纲视图右击完成的物体或集合，选 **标记为资产**。进入 **资产浏览器 → 当前文件**，选中新缩略图。

- 在目录树选中父级，点 **+** 新建子目录，拖入缩略图。按 **N** 编辑标签和描述。

![资产库根目录 · 资产库 · 源文件.blend · blender_assets.cats.txt · 目录 / 子目录](./assets/setup-tree.svg)

- 执行`文件 → 外部数据 → 打包资源`并保存工程，嵌入可打包的纹理。影片等无法打包的文件用相对路径随库保存。

- 保存目录修改，迁移时一并复制根目录的 **blender_assets.cats.txt**。它将资产上的目录标识映射为可读路径。

- 在目标工程浏览器顶栏选 **关联**，重载时同步源文件。**追加** 创建本地副本，**追加(重用数据)** 可复用先前导入的依赖。

![导入方式 · 同步更新 · 独立编辑 · 复用依赖](./assets/result-net.svg)
