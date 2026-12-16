---
name: wps-office-writer-merge-email
title: "邮件合并发送、地址字段与邮件格式"
description: "关联收件地址列，预览记录范围，选择 HTML 或纯文本。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 文字", "收件人", "邮件格式", "合并发送"]
sources:
  - title: "WPS文字收件人功能使用指南"
    url: "https://help.wps.cn/c/docs-yjhb/2104476764335624194"
  - title: "WPS文字查看合并数据功能使用指南"
    url: "https://help.wps.cn/c/docs-yjhb/2104476765027684354"
  - title: "WPS文字邮箱配置功能使用指南"
    url: "https://help.wps.cn/c/docs-yjhb/2104476765321285634"
  - title: "WPS文字合并发送功能使用指南"
    url: "https://help.wps.cn/c/docs-yjhb/2104476762771148801"
---

# 邮件合并发送、地址字段与邮件格式

文字连接数据源后，选择 `邮件合并 > 邮箱配置`，按邮箱服务商提供的发信账号和 SMTP 参数填写。该入口随版本提供。

1. 用 **收件人** 筛选并取消不参与合并的记录。同一邮箱若对应多行，可能收到多封邮件。

2. 选 **查看合并数据** 逐条切换，检查地址字段与正文各域是否对应同一收件人。

![收件人 · 邮件格式 · 合并发送](./assets/writer-merge-email.svg)

3. 打开 **合并发送**，收件人字段指定邮箱地址列，另填主题行。HTML 可保留排版，纯文本只保留文字。

4. 在此对话框确认后会按所选记录实际发信。只想看合并结果时，返回使用 **合并到新文档**。
