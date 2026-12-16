---
name: gws-templates
title: "邮件模板与按条件自动回复"
description: "保存常用草稿、覆盖已有模板，并用邮件过滤器触发自动回复。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Gmail", "模板", "预设回复"]
sources:
  - title: "在 Gmail 中创建模板"
    url: "https://support.google.com/mail/answer/14864208?hl=zh-Hans"
  - title: "创建用于过滤电子邮件的规则"
    url: "https://support.google.com/mail/answer/6579?hl=zh-Hans"
---

# 邮件模板与按条件自动回复

**Gmail → 设置 → 查看所有设置 → 高级 → 模板 → 启用 → 保存更改**

- 点“写邮件”，输入常用文字。若已自动插入签名，保存前检查是否会在复用时重复。

- 在撰写窗口底部点“更多选项 → 模板 → 将草稿保存为模板 → 另存为新模板”并命名。旧版资料也称其为预设回复。

- 在草稿或回复中点“更多选项 → 模板”，在“插入模板”下选择名称。插入的内容可单独修改。

![另存为新模板 → 新增条目 · 插入模板 → 可编辑草稿 · 发送模板 → 过滤器命中](./assets/diagram.svg)

- 要更新模板，先将其插入空白草稿，修改后点“将草稿保存为模板”，在“覆盖模板”下选择原名称。

- 自动回复时，打开“显示搜索选项”，限定发件人和主题，再点“创建过滤器 → 发送模板”，选择模板并创建过滤器。

- 在“过滤器和屏蔽的地址”中删除相应规则可停止自动回复。“删除模板”会永久移除已保存的文本。
