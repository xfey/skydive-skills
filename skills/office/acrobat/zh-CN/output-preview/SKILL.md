---
name: acrobat-output-preview
title: "输出预览、分色与油墨上限"
description: "模拟纸张与叠印，单独查看印版，定位超过总墨量上限的对象。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["输出预览", "分色", "总体油墨覆盖率", "对象检查器"]
sources:
  - title: "预览输出 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/previewing-output-acrobat-pro.html"
  - title: "对文档进行色彩管理"
    url: "https://helpx.adobe.com/cn/acrobat/using/color-managing-documents.html"
  - title: "在 Acrobat Pro 中打印分色"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/print-documents/color-print-quality/print-color-separations.html"
---

# 输出预览、分色与油墨上限

模拟纸张与叠印，单独查看印版，定位超过总墨量上限的对象。

1. 选`所有工具 > 使用印刷生产 > 输出预览`（经典界面`工具 > 印刷制作`）。将**模拟配置文件**设为印刷机 ICC，开关**模拟叠印**、**模拟纸张颜色**和**模拟黑色油墨**进行软校样。

2. 选**预览 > 分色**，分别开关印刷色印版和专色印版。单独显示时用黑色增强对比。关闭 K 版可找出仍出现在 C、M、Y 版的小黑字。

![青、品红、黄 → 60 + 60 + 60 · 黑版 → 100 K · 总体油墨覆盖率 → 280%](./assets/output-preview.svg)

3. 启用**总体油墨覆盖率**，输入印厂上限并选警告色。60C、60M、60Y、100K 合计 280%。**采样大小**只影响指针读数，警告区域保持不变。

4. 切到**颜色警告**查看多色黑或叠印。用**对象检查器**点可疑对象查看色彩空间、分辨率等属性。按住 `⌥`（Windows `Alt`）单击可把读数写入注释。
