---
name: zotero-full-text-lookup
title: "查找全文与配置 OpenURL 解析器"
description: "为记录补抓全文，打开出版商页面，或通过机构馆藏目录查询可用版本。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["查找全文", "文库检索", "OpenURL", "检索"]
sources:
  - title: "Zotero · Locate Menu"
    url: "https://www.zotero.org/support/locate"
  - title: "Zotero · File Renaming"
    url: "https://www.zotero.org/support/file_renaming"
  - title: "Zotero 8 · zh-CN · zotero.properties"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/zotero.properties"
---

# 查找全文与配置 OpenURL 解析器

右击一个或多个缺少全文的文献条目，选**查找全文**。Zotero 会尝试下载可获取的文件，并挂接到对应的上级条目。

1. 若没有新增文件，核对**信息**中的 DOI 和网址。标识符有效时仍可能只能到达详情页，全文另需订阅。

2. 需要出版页面时选中记录，点**检索**箭头中的**在线查看**。**打开文件目录**用于定位磁盘中已有的附件。

![查找全文 → 附加文件 · 在线查看 → 出版商页面 · 文库检索 → OpenURL 解析器](./assets/full-text-lookup.svg)

3. 机构馆藏访问在**设置 > 常规 > 检索**配置。选择**解析器**，或在**基准网址**填入图书馆的 OpenURL 服务地址。普通馆藏首页无法处理解析请求。

4. 回到条目，执行**检索 > 文库检索**。馆藏系统收到书目信息后可提供订阅全文、馆藏或申请入口。可用操作取决于当前条目。
