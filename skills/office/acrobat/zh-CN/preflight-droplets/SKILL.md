---
name: acrobat-preflight-droplets
title: "印前检查快捷批处理与结果分流"
description: "把配置文件绑定到快捷批处理，按检查结果分流文件和报告。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["印前检查", "创建快捷批处理", "报告"]
sources:
  - title: "使用快捷批处理或印前检查动作自动分析文档 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/automating-document-analysis-droplets-or.html"
  - title: "印前检查配置文件 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/preflight-profiles-acrobat-pro.html"
---

# 印前检查快捷批处理与结果分流

把配置文件绑定到快捷批处理，按检查结果分流文件和报告。

1. 选`所有工具 > 使用印刷生产 > 印前检查`，点**选项 > 创建快捷批处理**。在**快捷批处理设置**中指定配置文件。将 PDF 拖到生成的图标上即可处理。

2. 只检查时启用**运行印前检查配置文件而不应用修正**。否则选定配置中的修正可能改变匹配对象。为结果文件选复制、移动或保存别名。

![拖入 PDF → 同一配置 · 通过 → 成功文件夹 · 失败 → 错误文件夹与报告](./assets/preflight-droplets.svg)

3. 分别指定成功与错误文件夹，按需启用报告。复制保留原件位置，移动会改变文件位置。保存快捷批处理后把多份 PDF 拖到图标上。

4. 用**选项 > 编辑快捷批处理**修改分流或更换配置。通过只表示满足所选规则。如果未加入图像分辨率检查，分辨率就不参与判断。
