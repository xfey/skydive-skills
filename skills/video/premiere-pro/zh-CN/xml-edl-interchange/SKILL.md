---
name: premiere-pro-xml-edl-interchange
title: "序列交换：Final Cut Pro XML 与 CMX 3600 EDL"
description: "传递时间轴剪辑决策，保留源标识并依据参考文件核对回套结果。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["Final Cut Pro XML", "EDL", "CMX 3600", "套底", "时间码"]
sources:
  - title: "在 Premiere 中将项目导出为 Final Cut Pro XML"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/export-files/export-a-project-as-a-final-cut-pro-xml-file.html"
  - title: "在 Premiere 中将项目导出为 EDL 文件"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/export-files/export-a-project-as-an-edl-file.html"
  - title: "在 Premiere 中简化序列"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/change-clip-sequence/simplify-sequence.html"
---

# 序列交换：Final Cut Pro XML 与 CMX 3600 EDL

XML 描述分层剪辑结构，EDL 按卷名和时间码列出轨道事件。两者均需另备引用的媒体。

1. 激活序列，需精简副本时选**序列 > 简化序列**。保留起始时间码与帧率相同的参考视频供回套核对。

2. 分层时间轴选**文件 > 导出 > Final Cut Pro XML**。Premiere 写出 Final Cut Pro 7 XML，现代 .fcpxml 需转换。

3. 查看 **FCP 平移结果** 日志中的时间码。合并剪辑可能转为嵌套。需保留不兼容效果外观时，先渲染成中间文件。

![时间轴结构与交换格式](./assets/controls.svg)

4. 单轨交换选**文件 > 导出 > EDL**。在 **EDL 导出设置 (CMX 3600)** 中选择声画轨。卷名保持唯一，双方都支持长标识时启用**32 字符名称**。

5. 按 **Cmd+I**（Windows **Ctrl+I**）导入返回的兼容 XML 或 EDL，重链媒体，对照参考视频检查切点帧、溶解与变速。
