---
name: libreoffice-calc-sort
title: "多关键字排序与自然排序"
description: "按多个字段或内嵌数字排序，保持记录完整。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "排序", "排序关键字", "自然排序"]
sources:
  - title: "数据排序"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/database_sort.html"
  - title: "排序条件"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/12030100.html"
  - title: "Sort Options"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/12030200.html"
---

# 多关键字排序与自然排序

选中完整数据矩形，选择`数据 > 排序`。选区应含每条记录的所有相关列。

1. 按记录所在的行或列设定方向，指明标题行或列以免参与排序。

2. 选首个字段并设升序或降序。后续关键字仅用于细分前面键值相同的记录。

![关键字一 · 关键字二 · 自然排序](./assets/calc-sort.svg)

3. 在选项中启用自然排序可使 `A2` 排在 `A10` 前。区域设置和大小写选项也影响文字顺序。

4. 要保留原始顺序，可指定结果复制位置。目标空白区域应能容纳整个结果。
