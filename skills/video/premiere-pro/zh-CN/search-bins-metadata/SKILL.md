---
name: premiere-pro-search-bins-metadata
title: "搜索素材箱：元数据条件与动态结果"
description: "保存项目面板查询，区分动态匹配结果与普通素材箱。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["搜索素材箱", "元数据", "项目面板", "查找"]
sources:
  - title: "Premiere 中的搜索选项"
    url: "https://helpx.adobe.com/cn/premiere/desktop/organize-media/file-organization/search-options-in-premiere.html"
  - title: "在 Premiere 中使用高级搜索查找素材"
    url: "https://helpx.adobe.com/cn/premiere/desktop/organize-media/file-organization/find-assets-using-the-find-dialog.html"
  - title: "在 Premiere 中显示或隐藏元数据"
    url: "https://helpx.adobe.com/cn/premiere/desktop/organize-media/edit-metadata/show-or-hide-metadata-in-premiere.html"
---

# 搜索素材箱：元数据条件与动态结果

搜索素材箱列出符合条件的项目项引用，原始项目项保留在原素材箱中。

1. 按 **Shift+1** 打开**项目**，切到列表视图。从面板菜单打开**元数据显示**，显示**描述**或**日志注释**等字段。

2. 在项目搜索框输入文本，按名称及可搜索元数据筛选。清空搜索框恢复原视图。

3. 选**文件 > 新建 > 搜索素材箱**，指定元数据列、运算符和值。部分文字用**包含**，标识符可用精确匹配。

![项目元数据的双条件筛选](./assets/controls.svg)

4. 两项条件用**与**取交集，或用**或**匹配任意一项。若 A 匹配 1、2，B 匹配 2、3，则只有 2 同时符合两项。

5. 导入素材或修改元数据会更新结果。右键素材箱选**编辑搜索素材箱**可更改条件。需要手工维护成员时用普通素材箱。
