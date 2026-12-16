---
name: after-effects-mogrt-protected-time
title: "基本图形：动态图形模板导出与响应式时间"
description: "开放可编辑属性，用受保护区域固定模板在 Premiere 中变速时的动画时长。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["动态图形模板", "响应式设计", "基本图形", "Premiere"]
sources:
  - title: "用基本图形面板创建动态图形模板"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/motion-graphics/work-with-motion-graphics-templates/creating-motion-graphics-templates.html"
  - title: "在 After Effects 中创建和使用“响应式设计 - 时间”。"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/motion-graphics/add-responsive-design/responsive-design.html"
  - title: "School of Motion • How to Use the Essential Graphics Panel"
    url: "https://schoolofmotion.com/blog/essential-graphics-panel"
  - title: "星美男 AE 公开课 • 144 基本图形面板"
    url: "https://www.lookae.com/xmn-ae/"
---

# 基本图形：动态图形模板导出与响应式时间

响应式设计会保留受保护区域的时长。调整模板长度时，未受保护的区间按比例伸缩。

1. 打开 `窗口 > 基本图形`，在 **主要** 中选交付合成。把时间轴中的 **源文本** 和形状的 **填充 > 颜色** 拖入面板，给控件起好辨认的名字。

2. 用工作区域栏框住所需动画，选 `合成 > 响应式设计 - 时间 > 从工作区域创建受保护区域`。

![受保护区域、开场 • 12 帧、可拉伸停留段、结尾 • 12 帧](./assets/diagram.svg)

3. 也可用 **创建开场** 或 **创建结尾** 在两端生成初始长度为 **15%** 的区域。拖蓝色区域边缘包住所需关键帧，留出伸缩区间，再恢复完整工作区域。

4. 停在有代表性的帧，点 **设置海报时间**，再点 **导出动态图形模板**，选 **本地驱动器** 保存 `.mogrt`。

5. 在 Premiere 的 **图形模板** 面板安装模板。在序列中修剪实例时，只有未保护区间会变速。模板内音频不会随区间伸缩。
