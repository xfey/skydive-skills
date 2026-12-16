---
name: illustrator-variable-badges
title: "变量面板：CSV 字段绑定与数据集批量导出"
description: "变量面板将 CSV 列映射到动态对象，动作面板可为每个数据集导出独立命名的文件。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [变量, 数据集, CSV, 动作, 批处理]
sources:
  - title: "设置数据源文件"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/automate-visualize-data/automate-actions/set-up-data-source-files.html"
  - title: "导入数据源文件"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/automate-visualize-data/automate-actions/import-data-source-files.html"
  - title: "使用变量"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/automate-visualize-data/automate-actions/work-with-variables.html"
  - title: "创建新的动作"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/automate-visualize-data/automate-actions/record-actions.html"
  - title: "批处理选项"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/automate-visualize-data/automate-actions/batch-options.html"
---

# 变量面板：CSV 字段绑定与数据集批量导出

每个字段定义一个变量，每行数据提供一个数据集。对象绑定一次后即可切换记录，无需复制画板。

1. **定义 CSV 字段**　表头不含空格，例如 `Text,@Image`。普通字段表示文字，`@` 表示链接文件，`%` 表示图形数据，`#` 表示可见性（true/false）。仅表头加前缀。图像使用绝对路径，如 `/Users/me/a.png` 或 `C:\Images\a.png`。
2. **导入与绑定**　在 `窗口 > 变量` 点**导入**并选择 CSV。按 **V** 选中整个文字对象，选择对应变量，点**建立动态对象**。用相同方式绑定链接图像。

![变量与 CSV 字段类型 · 文字列与链接文件列 · 分别绑定两个对象](./assets/setup.svg)

3. **预览记录**　切换**数据集**查看文字溢出和图像边界。可见性字段需对目标对象使用**建立动态可见性**。
4. **录制导出**　在 `窗口 > 动作` 新建动作并点**记录**。用 `文件 > 导出 > 导出为` 设置格式和画板范围。导出后停止记录。
5. **批量执行**　在动作面板菜单选**批处理**，指定动作，设**来源 > 数据集**。勾选**覆盖动作中的“导出”命令**并选择目录。**文件 + 编号**在文档名后加三位数字。选**数据集名称**时各名称应唯一，以免文件重名。

![批处理数据集 · 预览第二行 · 文件 + 编号](./assets/result.svg)
