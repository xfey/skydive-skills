---
name: power-bi-tmdl-scripts
title: "用 TMDL 视图批量编辑元数据"
description: "生成所选对象的脚本，对比模型差异后应用格式更改。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["TMDL 视图", "createOrReplace", "元数据", "formatString"]
sources:
  - title: "使用 TMDL 视图 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-tmdl-view"
  - title: "Power BI桌面项目 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/developer/projects/projects-overview"
---

# 用 TMDL 视图批量编辑元数据

TMDL 描述模型对象。脚本选项卡保存生成脚本时的定义快照。

1. 打开 **TMDL 视图**，从**数据**窗格拖入度量值。若拖入整张表，脚本会包含子对象。

2. 保留生成的 `createOrReplace` 范围和缩进。替换整表时漏写的子对象可能被移除。

![批量修改格式](./assets/controls.svg)

3. 用 `Ctrl+F` 定位 `formatString: 0%`，仅将目标项换为 `formatString: 0.0%`。保留原 DAX 表达式。

4. 选**预览**对照当前模型。根据**输出**中的提示修正语法，再次修改后用**更新预览**。

5. **应用**会修改打开的模型，保存文件后持久化。若改动分区查询，需另行刷新数据。
