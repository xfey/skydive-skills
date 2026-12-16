---
name: acrobat-preflight-profiles
title: "自定义印前检查配置文件与报告"
description: "组合生产检查规则与修正，分别传递规则和检查结果。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["印前检查", "配置文件", "报告", "KFP"]
sources:
  - title: "印前检查配置文件 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/preflight-profiles-acrobat-pro.html"
  - title: "使用“印前检查”工具更正问题区域 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/correcting-problem-areas-preflight-tool.html"
  - title: "印前检查报告 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/preflight-reports-acrobat-pro.html"
---

# 自定义印前检查配置文件与报告

组合生产检查规则与修正，分别传递规则和检查结果。

1. 在`所有工具 > 使用印刷生产 > 印前检查 > 配置文件`选相近配置，点**选项 > 复制配置文件**。按输出条件命名副本，点**编辑**。受保护的原件可能需要使用解锁副本。

2. 选择字体、图像分辨率和色彩空间检查，逐项设阈值及严重程度。警告可记录需关注的条件，并与生产错误分级。

![配置文件 → 检查与修正 · 规则 → .kfp · 结果 → PDF 报告](./assets/preflight-profiles.svg)

3. 在**自定义修正**只加入该配置需要的校正。**分析**报告问题，**分析和修正**可能改写匹配对象。对副本执行后重新检查输出。

4. 用**结果 > 选项 > 创建报告**保存为 PDF、XML 或文本。分层 PDF 报告可单独显示各个未通过的条件。**选项 > 导出印前检查配置文件**把可复用规则保存为 KFP 文件。其他安装可用**导入印前检查配置文件**载入。
