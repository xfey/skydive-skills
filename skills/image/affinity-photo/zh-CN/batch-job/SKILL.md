---
name: affinity-photo-batch-job
title: "批处理作业的尺寸、格式与应用的宏"
description: "组合宏序列、按格式设置输出尺寸并并行处理多幅图像。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["批处理作业", "并行处理", "纵横比", "源", "应用的宏", "输出"]
sources:
  - title: "Affinity Photo 2 · 批处理作业"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Macros_Batch/batchjobs.html"
  - title: "Affinity Photo 2 · 字段输入表达式"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Workspace/expressions.html"
  - title: "Affinity Photo 2 · 宏"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Macros_Batch/macros.html"
---

# 批处理作业的尺寸、格式与应用的宏

组合宏序列、按格式设置输出尺寸并并行处理多幅图像。

1. 选择 **文件 > 新建批处理作业 > 添加**。在 **输出** 中指定目标位置并启用所需格式。打开各格式旁的选项分别配置编码。

2. 在格式行输入 **宽度** 和 **高度**。勾选 **纵横比** 保持比例。例如 JPEG 宽度设为 2048 px，TIFF 尺寸留空以保留原像素尺寸。

![批处理作业的尺寸、格式与应用的宏 · 源 · 应用的宏 · 输出](./assets/controls.svg)

3. 在支持表达式的尺寸栏中，`1024*2` 得到 2048。橙色表示等待按 **Return**（**Enter**）计算，红色表示无效表达式。逐份按比例缩放时，**调整文档大小** 支持输入 `50%`。

4. 依次在 **可用宏** 中选择已存条目并单击 **应用**，在 **应用的宏** 中核对顺序。**并行处理** 将图像分配给多个处理器线程。单击 **确定** 运行。
