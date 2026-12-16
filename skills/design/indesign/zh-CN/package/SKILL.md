---
name: indesign-package
title: "打包字体、链接、IDML 与印刷 PDF"
description: "收集可编辑版面的依赖文件，让打包后的文档指向复制的资源。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["打包", "文档字体", "链接", "IDML", "PDF"]
sources:
  - title: "打包 InDesign 文件以便输出"
    url: "https://helpx.adobe.com/cn/indesign/desktop/print/preflight/package-files-for-output.html"
  - title: "配置和使用预检面板"
    url: "https://helpx.adobe.com/cn/indesign/desktop/print/preflight/configure-and-use-the-preflight-panel.html"
  - title: "无法在早期版本中打开文档"
    url: "https://helpx.adobe.com/cn/indesign/desktop/troubleshoot/file-and-output-issues/cant-open-in-previous-versions.html"
---

# 打包字体、链接、IDML 与印刷 PDF

打包以 INDD 副本为基础创建新文件夹。随附资源由打包选项决定。

1. **清单**　打开 `文件 > 打包`，查看摘要中的字体及链接和图像。预览数据无法还原缺失原图，需先在 `窗口 > 链接` 重新链接。

2. **图形**　选打包并指定目标位置。同时启用复制关联图形和更新包中的图形链接。副本将引用包内 Links 文件夹。需要其他版本的资源时包含隐藏和非打印内容。

![源文档 · 外部链接和已安装字体 · 打包文件夹 · INDD、链接、字体及可选 IDML、PDF](./assets/package.svg)

3. **字体**　复制字体会把可复制的本地字体收集到 Document fonts。Adobe Fonts 激活的字体不在其中，接收方需另行激活。PDF 中嵌入的字体无法作为可编辑字体文件使用。

4. **附加文件**　勾选包含 IDML 用于交换，勾选包含 PDF（打印）并指定输出预设以供对照。创建打印说明可附加报告。单击打包完成。
