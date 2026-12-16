---
name: logic-pro-multitrack-export
title: "导出所有轨道与多输出文件"
description: "导出对齐的轨道，分开乐器返回通道并控制每个文件写入的处理。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["将所有轨道导出为音频文件", "分轨", "多输出"]
sources:
  - title: "Apple · Logic Pro · 将轨道导出为音频文件"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpb27f70f9/mac"
  - title: "Apple · Logic Pro · 为信号流通道条创建轨道"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp15757aa8/mac"
---

# 导出所有轨道与多输出文件

轨道导出生成各轨文件。子组大分轨则代表指定总线或输出处的合并声音。

1. 按 **⇧⌘E**（`文件 > 导出 > 所有轨道为音频文件`）。只需部分轨道时，选中它们，在 `文件 > 导出` 下选带轨道数量的命令。

2. 选 WAVE 和统一位深。需固定首尾时，导出所选轨道并将“范围”设为循环范围。保留起始空白以维持相对位置。

3. 多输出乐器选“每个轨道一个文件”合并各输出，或选“每个通道条一个文件”分别输出乐器辅助返回。

![共同起点与保留的空白](./assets/diagram.svg)

4. “旁通效果插件”排除插入效果。按所需混音平衡决定是否“包括音量/声像自动化”。“包括音频结尾”可能产生不同终点。

5. 将“正常化”设为关闭以保留增益关系。将轨道编号与名称标记拖入文件命名格式。共用发送效果需另行导出返回轨或大分轨。
