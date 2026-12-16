---
name: photoshop-conditional-batch-actions
title: "条件动作的分支设置与批处理输出覆盖"
description: "按文档属性选择动作分支，可跳过其中一个分支，并用批处理重定向录制的存储为命令。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [条件动作, 批处理, 存储为, 文件命名]
sources:
  - title: "在 Photoshop 中添加条件动作 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/automate-tasks/automation-settings-and-presets/add-conditional-actions.html"
  - title: "在 Photoshop 中批处理文件 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/automate-tasks/process-a-batch-of-files/batch-process-files.html"
  - title: "Photoshop 中的批处理和快捷批处理选项 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/automate-tasks/process-a-batch-of-files/batch-and-droplet-processing-options.html"
---

# 条件动作的分支设置与批处理输出覆盖

条件步骤在播放时检查当前文档或图层。分支动作与调用它们的主动作要放在同一个动作组中。

1. 在 `窗口 > 动作` 分别录制各分支。按尺寸分流时，可为 `文件 > 自动 > 限制图像` 录制不同上限。共同步骤留在分支之外。
2. 录制主动作，从面板菜单选 **插入条件**。在 **如果当前** 选择 **文档为正方形** 等条件。指定 **则播放动作** 和 **否则播放动作**，最多一项可设为 **无**。
3. 在条件后录制 `文件 > 存储为`，选好格式与压缩方式，停止录制。两个分支执行后都回到这个共同步骤。

![文档为正方形，判断形状，方图分支，其他分支](./assets/diagram.svg)

4. 在 `文件 > 自动 > 批处理` 选择主动作与源文件夹。将 **目标 > 文件夹** 指向单独目录，勾选 **覆盖动作中的“存储为”命令**。
5. 在 **文件命名** 中组合 **文档名称**、序号与 **扩展名**。覆盖只替换路径和文件名，保留格式设置，前提是动作中已录制 **存储为**。

![批处理分流，方图，其他，共同步骤](./assets/settings.svg)
