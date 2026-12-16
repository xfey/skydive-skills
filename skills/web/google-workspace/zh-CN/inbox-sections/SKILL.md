---
name: gws-inbox-sections
title: "多个收件箱与优先收件箱分区"
description: "选择基于搜索或重要性的收件箱布局，调整分区位置与显示数量。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Gmail", "多个收件箱", "优先收件箱"]
sources:
  - title: "通过多个收件箱管理您的电子邮件"
    url: "https://support.google.com/mail/answer/9694882?hl=zh-Hans"
  - title: "更改 Gmail 收件箱布局"
    url: "https://support.google.com/mail/answer/18522?hl=zh-Hans"
---

# 多个收件箱与优先收件箱分区

**Gmail → 设置 → 收件箱类型 → 多个收件箱 → 自定义**

- 每个分区各填一条“搜索条件”，如 `is:starred` 或 `label:review is:unread`。“部分名称”决定标题。

- 若星标邮件只应进入第一个分区，给第二条查询加上 `-is:starred`。不同分区的搜索结果可以重叠。

- 设定“页面大小上限”和“多个收件箱位置”，可放在主列表上方、下方或右侧。点“保存更改”。

![is:starred → 星标分区 · label:review is:unread → 待审分区 · is:important is:unread → 优先分组](./assets/diagram.svg)

- 使用内置分组时，点“设置 → 收件箱类型 → 优先收件箱 → 自定义”。通过各分区的“选项”选择内容和数量。

- 组合“未读的重要邮件”“已加星标”和“其他邮件”，也可加入自定义标签。读完邮件后它可能离开第一部分。

- 分区只影响展示方式。若要让某标签下的邮件离开主收件箱，可归档或用过滤器“跳过收件箱”。
