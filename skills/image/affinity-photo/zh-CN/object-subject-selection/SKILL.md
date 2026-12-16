---
name: affinity-photo-object-subject-selection
title: "2.6 的对象选择与选择主体"
description: "选择对应的本机模型来选取主体或局部，并控制是否包含被遮挡分隔的部分。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["机器学习", "分割", "显著性", "选择主体", "对象选择", "部件"]
sources:
  - title: "Affinity Photo 2 · 对象选择工具"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Tools/tools_objectSelection.html"
  - title: "Affinity Photo 2 · 选择主体 (ML)"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Selections/selections_selectSubject.html"
  - title: "Affinity Photo 2 · Affinity 与机器学习 (ML)"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Extras/machineLearning.html"
---

# 2.6 的对象选择与选择主体

选择对应的本机模型来选取主体或局部，并控制是否包含被遮挡分隔的部分。

1. 在 **2.6** 中打开 **设置 > 机器学习模型**。帮助列出的平台为配备 Apple 芯片的 macOS 13 及以上版本和 Windows 10/11 x64 或 Arm64。下载后在本机运行。

2. 安装 **显著性** 模型后，用 **选择 > 选择主体** 找出像素图层或放置图像中最突出的主体。**对象选择工具** 使用 **分割** 模型。

![2.6 的对象选择与选择主体 · 选择主体 · 对象选择 · 部件](./assets/controls.svg)

3. 悬停至出现斜线预览后单击。**多部分对象** 可包含不连通的部分。拖动可缩小范围，**⌥ 单击**（**Alt+单击**）细分部件，再加 **Shift** 进一步拆分。

4. **添加** 以绿色斜线预览，**扣减** 以红色预览。硬边可关闭 **柔化边缘**。单击 **优化** 进入边缘控制。
