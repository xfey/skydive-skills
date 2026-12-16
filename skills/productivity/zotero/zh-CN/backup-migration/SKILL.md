---
name: zotero-backup-migration
title: "完整备份与迁移数据目录"
description: "关闭文库后复制数据库与存储附件，并在新电脑上重新映射外部文件。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["数据存储位置", "zotero.sqlite", "storage"]
sources:
  - title: "Zotero · The Zotero Data Directory"
    url: "https://www.zotero.org/support/zotero_data"
  - title: "Zotero · How can I move my Zotero library to a different computer?"
    url: "https://www.zotero.org/support/kb/transferring_a_library"
  - title: "Zotero 8 · zh-CN · preferences.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/preferences.dtd"
---

# 完整备份与迁移数据目录

在**设置 > 高级 > 文件和文件夹 > 数据存储位置**点**打开数据文件夹**。找到包含 `zotero.sqlite` 和 `storage/` 的实际目录。

1. 若附件按需下载，完整离线备份前先把**同步 > 下载文件**切到**在同步时**并等同步完成。链接文件需从各自路径另行备份。

2. 完全退出 Zotero，将整个数据目录复制到按日期区分的备份中。SQLite 数据库保存记录和注释，仅靠自动生成的 `.bak` 不能恢复存储的 PDF。

![zotero.sqlite → 记录和注释 · storage/ → 本地存储文件 · 外部链接 → 单独备份](./assets/backup-migration.svg)

3. 迁移时两台电脑都退出 Zotero。单独保留目标机原目录。将完整源目录副本放到目标数据路径，不要合并数据库，也不要额外嵌套一层 Zotero 文件夹。

4. 打开副本，核对分类并打开本地 PDF，必要时重设**已链接附件的根目录**。工作数据库应放在云盘同步目录之外。导出再导入可能改变条目标识并破坏引注关联。
