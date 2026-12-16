---
name: illustrator-threaded-panels
title: "区域文字选项：分栏、内间距与文本串接"
description: "区域文字选项将文本框可用宽度分成多栏，串接端口可将溢出文字续排到另一框中。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [区域文字, 串接文本, 分栏, 内间距]
sources:
  - title: "向文本添加行和列"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/design-with-text/add-manage-text/add-rows-and-columns-to-text.html"
  - title: "为文本添加边距并调整首行基线"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/design-with-text/add-manage-text/add-margins-to-text-and-adjust-the-first-baseline.html"
  - title: "在对象之间创建文本串接"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/design-with-text/add-manage-text/create-text-threads-between-objects.html"
---

# 区域文字选项：分栏、内间距与文本串接

分栏控制单个区域内的文字流向。串接可让多个区域共享连续、可编辑的文本。

1. **定义区域**　用**文字工具**（**T**）拖出文本框。选中后打开 `文字 > 区域文字选项`，设置**内间距**，再设**列**的**数量**与**间距**。
2. **计算栏宽**　框宽 W、两侧内间距各 i、栏间距 g、栏数 N 时，栏宽为 **[W − 2i − (N − 1)g] ÷ N**。框宽 100 mm、内间距 5 mm、栏间距 4 mm 时，两栏各宽 43 mm。

![分配文字框的可用宽度 · 左右各留 5 mm · 两栏各 43 mm，中间留 4 mm](./assets/setup.svg)

3. **选择缩放行为**　勾选**固定**可保留栏宽，栏数随框宽变化。取消勾选则保持栏数、调整栏宽。用**文本流**指定按列或按行排列。
4. **串接**　红色加号表示文字溢出。用**选择工具**（**V**）点输出端口，光标载入文本后单击另一区域的路径，文字会自动续排。
5. **查看流向**　选 `视图 > 显示文本串接` 并选中关联框。修改文字、框宽或内间距时，后续文本框会按串接顺序重新排版。

![串接区域文字框 · 红色加号表示溢出 · 单击下一文本框建立串接](./assets/result.svg)
