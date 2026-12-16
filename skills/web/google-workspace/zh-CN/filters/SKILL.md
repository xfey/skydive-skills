---
name: gws-filters
title: "邮件过滤器、自动归档与转发"
description: "将已测试的搜索条件转为分流规则，控制是否处理现有会话。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Gmail", "过滤器", "筛选器", "转发", "归档"]
sources:
  - title: "创建用于过滤电子邮件的规则"
    url: "https://support.google.com/mail/answer/6579?hl=zh-Hans"
  - title: "自动向其他账号转发 Gmail 邮件"
    url: "https://support.google.com/mail/answer/10957?hl=zh-Hans"
---

# 邮件过滤器、自动归档与转发

**Gmail → 显示搜索选项 → 创建过滤器**

- 填入“发件人”“收件人”或“包含字词”，先点“搜索”检查结果，再打开搜索选项。也可选中邮件，点“更多操作 → 过滤此类邮件”。

- 同时选择“跳过收件箱（将其归档）”和“应用标签”，选择或新建标签。归档后仍可在“所有邮件”中找到。

- “永不将其标记为垃圾邮件”会改变命中邮件的垃圾邮件处理方式，宜先限定发件人和主题。

![应用标签 → 可包括旧邮件 · 跳过收件箱 → 归档 · 转发 → 仅新匹配邮件](./assets/diagram.svg)

- 使用“转发给”前，先在“设置 → 查看所有设置 → 转发和 POP/IMAP → 添加转发地址”验证目标地址。只转发匹配项时关闭全局转发。

- 勾选“同时将此过滤器应用于匹配的会话”可给已有邮件加标签。转发只针对新邮件，后续回复也须单独满足条件。

- 点“创建过滤器”。在“查看所有设置 → 过滤器和屏蔽的地址”中点“修改 → 继续 → 更新过滤器”，也可将所选规则导出为 XML。
