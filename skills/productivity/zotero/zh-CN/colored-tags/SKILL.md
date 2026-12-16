---
name: zotero-colored-tags
title: "彩色标签、数字快捷键与批量整理"
description: "把标签映射到数字 1–9，按交集筛选，并在整个文库拆分、合并或删除标签。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["分配颜色", "拆分标签", "重命名标签"]
sources:
  - title: "Zotero · Collections and Tags"
    url: "https://www.zotero.org/support/collections_and_tags"
  - title: "Zotero 8 · zh-CN · zotero.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/zotero.dtd"
---

# 彩色标签、数字快捷键与批量整理

在条目窗格**标签**栏点 **+**，输入名称后按 `Return`（`Enter`）。批量添加时将选中的多行拖到左下方的标签上。

1. 右击标签选择器中的标签，点**分配颜色…**，选**颜色**和**位置**后点**设置颜色**。每个文库最多设置九个位置。

2. 焦点在条目列表时按 `1`–`9`，为所选项添加或移除对应标签。**移除颜色**释放快捷键并保留标签。

![位置 1 → 按 1 切换 · 选中两个标签 → A ∩ B · A 改名为 B → 合并为一个](./assets/colored-tags.svg)

3. 点击多个标签会筛出同时具备它们的条目。再点一次取消单项筛选。关闭**显示自动标签**可隐藏导入的关键词。

4. 在选择器中**重命名标签…**会更新本文库所有使用处，改为已有名称即可合并。用**分割**按分隔符拆分复合标签，确认前核对分段。**删除标签…**影响本文库所有条目。
