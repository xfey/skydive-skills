---
name: zotero-creators-fields
title: "作者角色、机构名称与标题大小写"
description: "修正姓名拆分，保留机构全称，为 CSL 提供可转换大小写的标题。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["信息", "作者", "编辑", "句首大写"]
sources:
  - title: "Zotero · Adding Items to Zotero"
    url: "https://www.zotero.org/support/adding_items_to_zotero"
  - title: "Zotero · Zotero Item Types and Fields"
    url: "https://www.zotero.org/support/kb/item_types_and_fields"
  - title: "Zotero 8 · zh-CN · zotero.properties"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/zotero.properties"
---

# 作者角色、机构名称与标题大小写

选中记录，打开**信息**，先定**条目类型**再编辑作者。书籍章节要分别填写章节标题、书名和章节作者。更改类型可能丢弃字段。

1. 点击姓名左侧的角色，把作者改为编辑或译者。点 **+** 或按 `⇧Return`（`Shift+Enter`）添加下一位。排列顺序会影响引文。

2. 个人姓名用**显示两个输入框**分别填写姓和名。导入时颠倒可用**交换 名字/姓氏**，缩写留在名一栏。

![姓 + 名 → 个人作者 · 一个输入框 → 机构全称 · 作者 / 编辑 → CSL 角色](./assets/creators-fields.svg)

3. 机构作者选**显示一个输入框**，整体填入机构名。即使样式要求姓在前或缩写人名，机构名仍会完整保留。

4. 英文标题可右击标题字段转换成句首大写，再恢复专有名词和缩写的大写。需要标题式大写的 CSL 样式可在输出时转换。
