---
name: zotero-multiple-sources
title: "多重来源、排序与经典视图"
description: "在一处引注合并多篇文献，逐项设置定位符并控制 CSL 排序。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["多重来源", "保持文献自动排序", "经典视图"]
sources:
  - title: "Zotero 7 · zh-CN · zotero.dtd"
    url: "https://github.com/zotero/zotero/blob/7.0.30/chrome/locale/zh-CN/zotero/zotero.dtd"
  - title: "Zotero 8 · Release overview"
    url: "https://www.zotero.org/blog/zotero-8/"
  - title: "Zotero · Using the Zotero Word Plugin"
    url: "https://www.zotero.org/support/word_processor_plugin_usage"
  - title: "Zotero · Using The Zotero Word Plugin"
    url: "https://www.zotero.org/support/word_processor_plugin_usage_classic"
  - title: "Zotero 8 · zh-CN · zotero.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/zotero.dtd"
---

# 多重来源、排序与经典视图

打开 **Zotero > 添加/编辑引注**并选择第一条结果。出现气泡后继续输入下一篇的作者或标题，暂不确认整条引注。

1. 点各气泡分别设置页码、前缀或后缀，最后一次性确认。数字制 CSL 样式可能将连续编号合并为范围。

2. 样式定义排序规则时，**保持文献自动排序**会按规则排列。需要手动排序时取消勾选，再拖动气泡调整位置。

![第一篇 → A · 第 9 页 · 第二篇 → B · 第 32 页 · 一处引注 → A 与 B 一起排版](./assets/multiple-sources.svg)

3. 在 Zotero 7 的快速格式化栏点 **Z > 经典视图 > 多重来源…**。用箭头把条目加入右栏并调整顺序。先选中对应行再改细节。

4. Zotero 8 中切到**文献库**浏览并向同一引注添加来源。重新打开引注，移除单个气泡即可只删去该来源。
