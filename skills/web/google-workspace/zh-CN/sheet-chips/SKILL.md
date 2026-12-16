---
name: gws-sheet-chips
title: "单元格中的人员、文件与日期标签"
description: "用 @ 插入智能芯片、打开预览，并区分日期和下拉选项。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Google 表格", "智能芯片", "日期", "人员"]
sources:
  - title: "在 Google 表格中插入智能条状标签"
    url: "https://support.google.com/docs/answer/12319513?hl=zh-Hans"
  - title: "在单元格内创建下拉列表"
    url: "https://support.google.com/docs/answer/186103?hl=zh-Hans"
---

# 单元格中的人员、文件与日期标签

**Google 表格 → 单元格 → 输入 @ → 选择建议项**

- 在 `@` 后输入姓名或邮箱，插入人员智能条状标签。悬停查看联系信息。提及用户不会自动共享电子表格。

- 在 `@` 后输入部分云端硬盘文件名，选择对应的文件智能条状标签。悬停可预览，打开源文件仍需要权限。

- 输入 Google 日历活动标题并选择活动建议项，可预览具体会议，包含的信息比单独日期更完整。

![@ + 邮箱 → 联系人卡片 · @ + 文件名 → 文件预览 · @date → 日期选择器](./assets/diagram.svg)

- 用 `@date` 打开日期选择器，`@today` 插入当天日期。要让日期自动重算则用 `=TODAY()`。

- 需要状态选项时，点“插入 → 下拉菜单”或输入 `@` 后选“下拉菜单”。在“数据 → 数据验证”中修改选项。

- 单元格可混排文字与智能条状标签。公式引用包含多个标签的单元格时会受限，需计算时每格放一个标签。
