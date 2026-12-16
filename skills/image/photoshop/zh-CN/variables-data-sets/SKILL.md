---
name: photoshop-variables-data-sets
title: "变量定义、CSV 数据组导入与分组导出"
description: "把文字、像素内容与可见性绑定到具名列，预览记录并逐组导出分层文件。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [变量, 数据组, CSV, 像素替换, 批量套版]
sources:
  - title: "在 Photoshop 中创建数据驱动图形 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/automate-tasks/data-driven-graphics/create-data-driven-graphics.html"
  - title: "在桌面版 Photoshop 中导入变量数据集 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/automate-tasks/data-driven-graphics/import-variable-data-sets-from-external-files.html"
---

# 变量定义、CSV 数据组导入与分组导出

变量把图层属性关联到字段。数据组为每个变量提供一个值。CSV 表头之后每行对应一个数据组。

1. 打开 `图像 > 变量 > 定义`。文字图层可选 **文本替换**，像素图层可选 **像素替换**，需要控制显隐的图层选 **可见性**。变量名不含空格。
2. 像素替换中，**适合** 把完整图像等比放入原边界，**填充** 按比例铺满边界。设对齐位置，勾选 **剪切到定界框** 裁掉溢出部分。
3. CSV 表头与变量名逐一对应，如 `label,photo,sale`。数据行 `青苔,moss.jpg,true` 分别提供文字、相对路径与可见性。含英文逗号的字段用英文双引号括起。

![数据组预览，模板，显示，隐藏](./assets/diagram.svg)

4. 选 `文件 > 导入 > 变量数据组`。名称唯一时用第一列作为数据组名称。在 `图像 > 变量 > 数据组` 逐行预览。
5. 选 `文件 > 导出 > 数据组作为文件`，文件名包含数据组名称，全部导出为 PSD。

![CSV 表头，label，photo，sale](./assets/settings.svg)
