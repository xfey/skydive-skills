---
name: power-bi-export-pdf-powerpoint
title: "导出 PDF 页面与静态 PowerPoint"
description: "选择 Desktop 或服务端导出路径，控制要保留的报表状态。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["导出", "PDF", "PowerPoint", "当前值"]
sources:
  - title: "将Power BI报表导出到 PDF | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/collaborate-share/end-user-pdf"
  - title: "将报表导出到PowerPoint | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/collaborate-share/end-user-powerpoint"
  - title: "从 Power BI Desktop 发布语义模型和报表 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/desktop-upload-desktop-files"
---

# 导出 PDF 页面与静态 PowerPoint

每个导出页保留固定视图，输出中的切片器不能交互。

1. 在 Desktop 打开报表 → **文件 → 导出 → 导出为 PDF**。每个可见报表页各占一页，不包括隐藏页与工具提示页。

2. 静态演示文稿需先发布，在 **Power BI 服务**打开报表。选**导出 → PowerPoint**，选择以图像方式导出。

![导出路径](./assets/controls.svg)

3. **当前值**保留当前切片器与筛选变化，**默认值**使用作者保存的状态。滚动视觉对象只导出顶部内容。

4. 用**排除隐藏的报表选项卡**去掉辅助页，或用**仅导出当前页**只导出当前报表页。

5. 每个纳入的报表页成为一张幻灯片图像。需要钻取或查看更新数据时，通过链接打开报表。
