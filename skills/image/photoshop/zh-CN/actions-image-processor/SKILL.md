---
name: photoshop-actions-image-processor
title: "动作录制与图像处理器批量转换"
description: "将动作中的编辑步骤与尺寸调整、配置文件转换及 JPEG、PSD、TIFF 输出分开设置。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [动作, 图像处理器, 批处理, JPEG, sRGB]
sources:
  - title: "在 Photoshop 中录制动作 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/automate-tasks/create-record-actions/record-an-action.html"
  - title: "在 Photoshop 中使用图像处理器转换文件 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/automate-tasks/process-a-batch-of-files/convert-files-with-the-image-processor.html"
  - title: "LFL#26 How to Make Actions in Photoshop - PhotoshopCAFE"
    url: "https://photoshopcafe.com/lfl26-make-actions-photoshop/"
---

# 动作录制与图像处理器批量转换

**图像处理器** 负责开图与写入文件。动作只录制需要在每个文档执行的编辑命令。

1. 打开 `窗口 > 动作`。在经典列表视图新建动作组，点 **创建新动作**，指定组后点 **记录**。
2. 执行编辑操作并点 **停止**。省略 **打开、存储为、关闭**。若命令按图层名选取，所有文件都要有对应图层名。
3. 选 `文件 > 脚本 > 图像处理器`，指定源与输出文件夹。可选多种格式。**JPEG 品质** 范围 **0–12**。**调整大小以适合** 在指定宽高范围内保持原比例。

![调整大小以适合，3 ∶ 2，2 ∶ 3，长边上限 2048 px](./assets/diagram.svg)

4. 宽高填同一个上限即可统一限制横竖图的长边。网页 JPEG 勾选 **将配置文件转换为 sRGB** 和 **包含 ICC 配置文件**。在 **运行动作** 选组和动作，点 **运行**。
5. 若每张都会弹窗，在 **动作** 面板关闭该命令旁的对话框开关。

![批处理设置，动作，调整大小以适合，JPEG](./assets/settings.svg)
