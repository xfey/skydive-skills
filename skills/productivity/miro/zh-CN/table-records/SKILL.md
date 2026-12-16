---
name: miro-table-records
title: "表格导入、字段映射与同步视图"
description: "将 Excel 数据或画布对象转成记录，粘贴表格时决定后续编辑是否同步。"
app: miro
app_name: "Miro"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["Excel 导入", "来源单元格", "字段类型", "同步视图"]
sources:
  - title: "Tables"
    url: "https://help.miro.com/hc/en-us/articles/22760922335506-Tables"
  - title: "Shortcuts and hotkeys"
    url: "https://help.miro.com/hc/en-us/articles/360017731033-Shortcuts-and-hotkeys"
---

# 表格导入、字段映射与同步视图

将 Excel 数据或画布对象转成记录，粘贴表格时决定后续编辑是否同步。

1. 选 `Formats and Flows → Table`，单击放置。导入 Excel 时选 `Tools, Media and Integrations → Upload → My device` 打开 `.xlsx`。

2. 选 `Convert to table`，设置 `Use first row as headers` 后点 `Select`。Excel 上传上限为 500 行、30 列。`Convert to grid` 生成用于空间排布的网格。

3. 拖卡片或便签到蓝色插入线上。卡片属性映射到对应字段，便签正文写入新记录的第一列。

![来源单元格 · 字段类型 · 同步视图](./assets/diagram.svg)

4. 点最右列顶部的 `+`，选预设或自定义字段类型，填信息后点 `Save`。隐藏字段可保留数据，仅从当前视图移除。

5. 用 `⌘C`、`⌘V`（`Ctrl+C`、`Ctrl+V`）复制粘贴表格。选同步表格共享记录，选新表格独立编辑。同步视图的权限取决于原始白板。
