---
name: zotero-citation-locators
title: "页码定位符、前后缀与省略作者"
description: "单独设定一次引用的页码和措辞，保留原出版页码及其他引注。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["定位符", "前缀", "后缀", "省略作者"]
sources:
  - title: "Zotero 8 · Release overview"
    url: "https://www.zotero.org/blog/zotero-8/"
  - title: "Zotero · Using the Zotero Word Plugin"
    url: "https://www.zotero.org/support/word_processor_plugin_usage"
  - title: "Zotero · Using Zotero with Google Docs"
    url: "https://www.zotero.org/support/google_docs"
  - title: "Zotero 8 · zh-CN · integration.ftl"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/integration.ftl"
---

# 页码定位符、前后缀与省略作者

点击已有引注，选 **Zotero > 添加/编辑引注**，再点文献气泡。这里的设置仅作用于该文献的本次引用。

1. 默认页码定位符可填 `127-129`，也可换成章、卷等单位。页码缩写交给样式处理，文库中仍保留文章完整页码。

2. 在快速格式化栏中选好条目后、插入引注前输入 `p34`，即可指定第 34 页。Zotero 8 英文界面还可在来源后输入 `line 10` 并按 `Return`（`Enter`）指定第 10 行。

![条目页码 → 120–149 · 引用位置 → 127–129 · 正文已有作者 → （2024，127–129 页）](./assets/citation-locators.svg)

3. 用**前缀**输入“参见”等引导词，**后缀**可补充定位符不支持的说明。文字保存在这些字段中，刷新时仍可保留。

4. 作者已写在正文中时，著者—年份制引注可勾选**省略作者**。参考文献表中仍会显示作者。
