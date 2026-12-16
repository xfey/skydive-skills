---
name: powertoys-newplus-templates
title: "创建带动态文件名的 New+ 模板"
description: "复用整个目录树，在创建时展开日期、父文件夹及环境变量。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["New+", "模板", "文件名变量"]
sources:
  - title: "New+ · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/newplus"
---

# 创建带动态文件名的 New+ 模板

复用整个目录树，在创建时展开日期、父文件夹及环境变量。

1. 启用 **PowerToys 设置 > New+**。在资源管理器右键文件夹，选择 **New+ > 打开模板**。放入文件、快捷方式或完整文件夹。

2. 修改**模板位置**可切换模板库。文件夹优先排列。隐藏开头的数字、空格和点，便可用数字排序而不显示前缀。

3. 启用**替换模板文件名中的变量**。`$YYYY-$MM-$DD` 表示日期，小写 `$mm` 是分钟。`%USERNAME%` 会展开为环境变量值。

![模板库 — 打开模板 → 文件名 — $YYYY-$MM-$DD → 创建 — New+ → 重命名](./assets/diagram.svg)

4. 仅在模板子文件夹中使用 `$PARENT_FOLDER_NAME`。展开值中的非法文件名字符会替换为空格。

5. 右键目标文件夹，在 **New+** 中选择模板。资源管理器会选中新副本以便立即重命名，原模板保留在库内。
