---
name: davinci-resolve-relink-source-folders
title: "重新链接所选片段、更改源文件夹与套底锁定"
description: "重映射目录结构未变的路径，搜索移位素材，或单独修正时间线错配片段。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["重新链接", "媒体离线", "源文件夹", "套底锁定"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 405–408, 1158"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=405"
---

# 重新链接所选片段、更改源文件夹与套底锁定

重新链接改变媒体池项目引用的媒体，影响所有使用位置。套底锁定针对单个时间线片段与媒体池项目的关联。

1. 按 **Shift+2** 到媒体页，在媒体池列表比较文件路径、文件名、起始时间码与时长。遇到重名素材先按原磁盘或摄影机分组选中。

2. 仅根目录改变时，右键选中片段 → `更改源文件夹`。将旧路径前缀替换为新位置，保留相对目录。

3. 文件重新整理后用 `重新链接所选片段`，指定最近的共同上级目录。深度搜索可继续在子目录中查找遗漏项。

![替换根路径、查找文件与重新指定时间线片段](./assets/diagram.svg)

4. 重新链接按文件名与时间码匹配。不同存储卡可能两者均重复。缩小搜索目录，对照参考剪辑的首个使用帧。

5. 剪辑页上单段错配时，先在媒体池选对源片段，再右键点击时间线片段 → `使用媒体池片段套底锁定`。所选素材不得短于目标片段。时间码不符时，源首帧对齐目标片段起点。
