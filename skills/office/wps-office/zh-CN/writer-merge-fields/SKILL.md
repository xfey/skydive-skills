---
name: wps-office-writer-merge-fields
title: "邮件合并数据源、域映射与 Next 域"
description: "连接工作表记录，用 Next 域控制同页多条数据的切换。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 文字", "域映射", "源行", "Next 域", "合并域"]
sources:
  - title: "如何进行邮件合并"
    url: "https://help.wps.cn/c/docs-cjwt/2114920582486679554"
  - title: "WPS文字数据源功能使用指南"
    url: "https://help.wps.cn/c/docs-yjhb/2104476764729888770"
  - title: "WPS文字插入合并域功能使用指南"
    url: "https://help.wps.cn/c/docs-yjhb/2104476764021051394"
  - title: "WPS文字域映射功能使用指南"
    url: "https://help.wps.cn/c/docs-yjhb/2104476763404488706"
  - title: "WPS文字插入Next域功能使用指南"
    url: "https://help.wps.cn/c/docs-yjhb/2104476763710672898"
  - title: "Guide to Using the Mail Merge Feature in WPS Docs for Mac"
    url: "https://help.wps.com/c/wps-docs-references-toc/2103063672275980289-guide-to-using-the-mail-merge-feature-in-wps-docs-for-mac"
---

# 邮件合并数据源、域映射与 Next 域

在文字中选 `引用 > 邮件合并`（部分版本为 **邮件**）。Word 的邮件选项卡在 WPS 需从引用调出。在 **邮件合并 > 打开数据源** 选择工作簿与记录所在工作表。

1. 首行用唯一字段名。前导零有意义的编码应在源表中存为文本。

2. 逐处定位后点 **插入合并域**，选择相应字段。手打显示用的括号不会产生合并域。

![源行 · Next 域 · 合并域](./assets/writer-merge-fields.svg)

3. 用 **域映射** 将左侧模板域对应到右侧改过名的源列。切换记录前，各域都从同一行取值。

4. 同页排多条记录时，从第二组起在每组开头 **插入Next域**。放在同组两字段之间会把两行数据拼在一起。
