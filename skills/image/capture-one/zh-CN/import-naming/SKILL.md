---
name: capture-one-import-naming
title: "导入命名令牌与计数器来源"
description: "格式中可用的令牌随导入、联机拍摄和导出环节而变。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["图像名称", "相机计数器", "作业名称", "子名称", "Image Name", "Camera Counter", "Job Name", "Sub Name"]
sources:
  - title: "How can I name images on import into a Catalog?"
    url: "https://support.captureone.com/hc/en-us/articles/360002515578-How-can-I-name-images-on-import-into-a-Catalog"
  - title: "Tokens and their definitions"
    url: "https://support.captureone.com/hc/en-us/articles/360002578618-Tokens-and-their-definitions"
  - title: "Cross Recipe Tokens tool"
    url: "https://support.captureone.com/hc/en-us/articles/4406101439633-Cross-Recipe-Tokens-tool"
  - title: "Naming images when capturing"
    url: "https://support.captureone.com/hc/en-us/articles/360002550337-Naming-images-when-capturing"
  - title: "Capture One 16.9.1 发行说明"
    url: "https://support.captureone.com/hc/zh-cn/articles/40617282859677"
---

# 导入命名令牌与计数器来源

**格式**中可用的令牌随导入、联机拍摄和导出环节而变。

1. 打开**导入图像 > 命名 > 格式 > …**。插入 **[图像名称]** 保留原文件主名。拖动令牌排序，在令牌间直接输入短横线或下划线。

2. macOS 16.9 起（Windows 16.9.1 起），重命名后仍可用 **[来源文件名称]** 取回原名。用**四位计数器**生成补零序号。在命名工具的 **…** 菜单设置导入计数器，从**示例**读取结果。

![图像名称 (DSC_8042) · 四位计数器 (0001 → 0002) · 作业名称 (多配方共用)](./assets/controls.svg)

3. 联机拍摄时 **[相机计数器]** 读取机身传来的编号。软件的拍摄计数器独立递增。

4. 导出时在**跨配方令牌 > 作业名称**填写共用值，各配方插入 **[作业名称]**。**[子名称]** 自 14.3 起已移除，配方专用文字直接写入格式栏。
