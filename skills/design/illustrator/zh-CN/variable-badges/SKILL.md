---
name: illustrator-variable-badges
title: "用 CSV 变量批量生成活动胸牌"
description: "把姓名和链接照片绑定到变量，再用动作将各行数据导出为独立编号文件。"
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

# 用 CSV 变量批量生成活动胸牌

一份模板对应所有参会者。姓名保留为可编辑文字，示例头像使用链接图像。

1. 准备 UTF-8 CSV，表头为 `Name,@Photo`，每人一行，如 `林,/Users/me/lin.jpg`（Windows `林,C:\Photos\lin.jpg`）。图片用绝对路径，只有表头加 **@**。
2. 在 `窗口 > 变量` 点**导入**，选 CSV。用**选择工具（V）**选整个姓名文字对象，在面板点 **Name**，再点**建立动态对象**。

![将两列数据绑定到胸牌，姓名与链接图片字段，文字与头像占位对象](./assets/setup.svg)

3. 选链接头像，同样绑定 **Photo**。切换**数据集**，查看最长姓名与头像裁切位置。
4. 在 `窗口 > 动作` 新建动作并点**记录**，用 `文件 > 导出 > 导出为` 导出 PNG，勾选**使用画板**，然后停止记录。
5. 在**动作**面板菜单选**批处理**。指定刚录的动作，设**源 > 数据集**，勾选**覆盖动作中的“导出”命令**，指定目录，文件名选**文件 + 编号**，避免重名。

![按数据集批量处理，预览下一位参会者，每行导出一张编号 PNG](./assets/result.svg)
