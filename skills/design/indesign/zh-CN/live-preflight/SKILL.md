---
name: indesign-live-preflight
title: "实时预检规则、检查范围与嵌入配置文件"
description: "建立符合生产条件的检查项，按页定位错误并共享规则。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["预检", "定义配置文件", "IDPP", "有效分辨率"]
sources:
  - title: "配置和使用预检面板"
    url: "https://helpx.adobe.com/cn/indesign/desktop/print/preflight/configure-and-use-the-preflight-panel.html"
  - title: "创建和管理印前检查配置文件"
    url: "https://helpx.adobe.com/cn/indesign/desktop/print/preflight/create-and-manage-preflight-profiles.html"
  - title: "查看和解决印前检查错误"
    url: "https://helpx.adobe.com/cn/indesign/desktop/print/preflight/view-and-resolve-preflight-errors.html"
  - title: "开启或关闭实时预检"
    url: "https://helpx.adobe.com/cn/indesign/desktop/print/preflight/live-preflighting.html"
---

# 实时预检规则、检查范围与嵌入配置文件

状态指示器反映当前范围内违反活动配置文件的项目。绿色只表示启用的检查项已通过。

1. **启用**　打开 `窗口 > 输出 > 预检` 并开启监测。在**预检选项**选择所有图层、可见图层或可见且可打印图层。指定页码范围及是否包含粘贴板和非打印对象。

2. **定义**　选择定义配置文件并新建。检查缺失或已修改的链接、缺失字体和溢流文本。在图像和对象中指定输出要求的最低有效分辨率。按需启用色彩空间与出血检查。

![下限 · 250 ppi · 缩放 100% · 有效 300 ppi · 同一原图放大 · 缩放 150% · 有效 200 ppi](./assets/live-preflight.svg)

3. **应用**　保存后在面板选用该配置。展开类别与错误，单击页码定位并查看对象详情。300 ppi 原图放大到 150% 后有效分辨率为 200 ppi。

4. **共享**　文档可嵌入一个自定义配置文件，也可用导出配置文件共享 `.idpp`。预检选项决定打开文档时使用嵌入式配置文件还是工作配置文件。
