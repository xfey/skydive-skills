---
name: zotero-metadata-reports
title: "含笔记的元数据报告与排序控制"
description: "从所选条目生成 HTML 清单，或沿用分类的列排序输出报告。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["生成分类报告", "HTML", "笔记"]
sources:
  - title: "Zotero · Reports"
    url: "https://www.zotero.org/support/reports"
  - title: "Zotero · Sorting"
    url: "https://www.zotero.org/support/sorting"
  - title: "Zotero 8 · zh-CN · zotero.properties"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/zotero.properties"
---

# 含笔记的元数据报告与排序控制

右击多条选中记录，选**生成条目报告…**。HTML 报告包含书目字段、笔记和附件信息，默认按标题升序排列。

1. 需要其他顺序时，打开分类，点击**添加日期**等列标题排序。生成前可再次点击反转方向。

2. 右击左栏分类选**生成分类报告…**，报告会沿用当前列表顺序。动态集合可用**生成搜索结果报告…**。

![选中多行 → 按标题排序 · 分类 → 当前排序 · HTML 报告 → 字段和笔记](./assets/metadata-reports.svg)

3. 要集中查看笔记，可单选各子笔记而非整条上级记录。内置报告字段布局固定，隐藏文库列不会删除报告字段。

4. 在报告窗口选**文件 > 保存…**保留 HTML 副本，或用**文件 > 打印…**输出到纸张或系统 PDF 目标。修改来源排序后重新生成。
