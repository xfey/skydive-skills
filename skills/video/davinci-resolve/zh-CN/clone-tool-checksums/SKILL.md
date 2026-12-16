---
name: davinci-resolve-clone-tool-checksums
title: "克隆工具的多目标复制与校验和验证"
description: "将源文件夹同时复制到多个磁盘，按各目标的报告验证副本。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["克隆工具", "媒体存储器", "校验和", "SHA 256"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 370–371"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=370"
---

# 克隆工具的多目标复制与校验和验证

克隆工具可在导入前复制源目录结构。每个作业可写入多个目标，并分别报告验证结果。

1. 按 **Shift+2** 到媒体页，点击媒体池工具栏的 `克隆` → `添加作业`。从媒体存储器将磁盘或文件夹拖到源区域。

2. 逐个将输出文件夹拖到目标区域，或在媒体存储器右键点击文件夹，设为克隆目标。需要相同副本时给同一作业添加多个目标。

3. 在克隆工具选项中开启保留文件夹名称（Preserve Folder Name）以保留源目录最外层名称。内部子目录结构始终保留。

![同一源作业输出到两个目标并分别生成校验报告](./assets/diagram.svg)

4. 在选项菜单选择校验和（Checksum）。MD5、SHA 256 与 SHA 512 均比较源文件和副本的哈希值。更复杂的算法可能延长作业时间。

5. 点击 `克隆`。查看**每个**目标磁盘根目录下的校验报告。某个磁盘校验通过只说明该份副本与源一致。
