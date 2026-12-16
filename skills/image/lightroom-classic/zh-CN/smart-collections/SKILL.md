---
name: lightroom-classic-smart-collections
title: "智能收藏夹的规则与嵌套匹配"
description: "智能收藏夹随元数据变化更新成员，可嵌套全部、任一和排除条件。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["智能收藏夹", "匹配", "关键词", "目标收藏夹"]
sources:
  - title: "如何在 Lightroom Classic 中创建照片收藏夹？"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/organize-photos-in-lightroom-classic/photo-collections.html"
  - title: "Lightroom Classic 中的智能收藏夹条件"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/organize-photos-in-lightroom-classic/smart-collections-criteria-in-lightroom-classic.html"
  - title: "Why use collections to organize photos? | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/collections-organize-photos/"
---

# 智能收藏夹的规则与嵌套匹配

执行**图库 > 新建智能收藏夹**，或点**收藏夹 > + > 创建智能收藏夹**。命名后选择存放它的收藏夹集。

1. **匹配全部**要求同时满足，**任一**取并集，**无**排除符合任一条件的照片。点 **+** 增加规则。
2. 按住 **Option**（Windows **Alt**）让 **+** 变为 **#**，点按后在“全部”下嵌入“任一”组，即可让星级门槛同时适用于两种文件类型。

![星级 ≥ 4 · RAW 或 DNG · 全部匹配](./assets/controls.svg)

3. 规则搜索整个目录。添加**文件夹**条件可限制范围。双击智能收藏夹修改查询，改动相关元数据即可让照片退出匹配。
4. 手动选片时，右键普通收藏夹选**设置为目标收藏夹**，按 **B** 切换成员资格。拖放缩览图无法覆盖智能规则。
