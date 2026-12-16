---
name: wps-office-writer-redaction
title: "AI 文档脱敏与可逆遮挡"
description: "指定敏感信息类别，逐条核对替换内容并保存脱敏副本。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 文字", "AI文档脱敏", "部分脱敏", "全部脱敏"]
sources:
  - title: "文档脱敏功能使用指南"
    url: "https://help.wps.cn/c/wps-vip-service-hygn/2100068838160789505"
  - title: "WPS文字输出为PDF功能使用指南"
    url: "https://help.wps.cn/c/docs-ksrm/2104741989903355905"
---

# AI 文档脱敏与可逆遮挡

在提供该功能的文字版本中选 `会员专享 > 输出为PDF > AI文档脱敏 > 发起脱敏`。需相应会员权益，入口随地区与版本变化。

1. 工具读取并解析文档后，可选人名、地址、手机号、邮箱等类别。需要扫描全部类别时才全选。

2. 在右侧脱敏信息面板对照 **原文**、**脱敏后** 和 **修订说明**。可切换部分脱敏或全部脱敏，重名与歧义项逐条核对。

![识别项 · 部分脱敏 · 全部脱敏](./assets/writer-redaction.svg)

3. 误报选 **忽略**，单条确认选 **替换**，其余可用 **一键脱敏**。生成的脱敏稿与原文分开保存。

4. WPS 明确说明该流程可逆，原文仍保留。脱敏稿是独立的处理副本，不能据此认定 PDF 底层信息已被永久删除。
