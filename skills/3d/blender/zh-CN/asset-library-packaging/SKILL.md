---
name: blender-asset-library-packaging
title: "打包可迁移的资产浏览器资源库"
description: "打包纹理，整理资产目录，按更新与复用需求选择关联或追加方式。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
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

# 打包可迁移的资产浏览器资源库

把库根目录、目录文件和源工程一起迁移。资产目录的分类独立于磁盘文件夹结构。

1. 建立 **StudioKit** 文件夹，在`编辑 → 偏好设置 → 文件路径 → 资产库`点 **+** 添加它。把源文件 **Props.blend** 存在里面。
2. 在大纲视图右击完成的物体或集合，选 **标记为资产**。进入 **资产浏览器 → 当前文件**，选中新缩略图。
3. 在目录树点 **+** 创建 **Props**，再建子目录 **Ceramics**。将缩略图拖进去，按 **N** 添加描述和搜索标签。

![资产库根目录 · StudioKit · Props.blend · blender_assets.cats.txt · Props / Ceramics](./assets/setup-tree.svg)

4. 执行`文件 → 外部数据 → 打包资源`并保存工程，嵌入可打包的纹理。影片等无法打包的文件用相对路径随库保存。
5. 保存目录修改。复制 StudioKit 时带上根目录的 **blender_assets.cats.txt**，它记录目录标识与路径的对应关系，只复制工程会丢失库的分类层级。
6. 在另一工程的浏览器顶栏选择 StudioKit。要跟随源文件更新选 **关联**，要独立副本选 **追加**，想复用已导入的依赖则选 **追加(重用数据)**。

![导入方式 · 同步更新 · 独立编辑 · 复用依赖](./assets/result-net.svg)
