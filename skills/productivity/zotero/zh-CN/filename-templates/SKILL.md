---
name: zotero-filename-templates
title: "自动重命名与文件名模板"
description: "用作者、年份和标题生成文件名，按字段是否有值添加分隔符并限制长度。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["文件名模板", "firstCreator", "truncate"]
sources:
  - title: "Zotero 8 · Release overview"
    url: "https://www.zotero.org/blog/zotero-8/"
  - title: "Zotero · File Renaming"
    url: "https://www.zotero.org/support/file_renaming"
  - title: "Zotero · Why do attachments have names like “PDF” or “Accepted Version” instead of their filenames in the items list?"
    url: "https://www.zotero.org/support/kb/attachment_title_vs_filename"
  - title: "Zotero 8 · zh-CN · preferences.ftl"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/preferences.ftl"
---

# 自动重命名与文件名模板

打开**设置 > 常规 > 自定义文件名格式...**。编辑**文件名模板**，用有代表性的上级条目查看**预览**。

1. 默认值为 `{{ firstCreator suffix=" - " }}{{ year suffix=" - " }}{{ title truncate="100" }}`。变量名保留英文，无需添加扩展名。

2. `{{ firstCreator }}` 取作者摘要，`{{ year }}` 从上级条目日期取年。变量有值时才附加后缀。去掉截断参数，写成 `{{ title }}` 即取完整标题。

![firstCreator → Chen -  · year → 2024 -  · title truncate="8" → Indexing](./assets/filename-templates.svg)

3. 在 7 中改完元数据后，右击已有附件选**按父级元数据重命名文件**。8 中的**自动重命名文件**会让符合条件的文件名随元数据更新。已有附件可用**重命名文件…**预览批量修改，或点文件名旁的**重命名文件以匹配上级条目**处理单个文件。

4. **重命名链接的文件**也会修改外部文件名。文件名改变后，列表里的附件标题仍可能显示为“PDF”。
