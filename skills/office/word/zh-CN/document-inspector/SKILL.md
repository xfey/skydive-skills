---
name: word-document-inspector
title: "文档检查器与隐藏的修订信息"
description: "定位隐藏内容和元数据，按类别删除，区分真正移除与隐藏标记。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["文档检查器", "文档属性", "隐藏文字", "全部删除"]
sources:
  - title: "通过检查文档、演示文稿或工作簿删除隐藏数据和个人信息 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/office/collab-files/remove-hidden-data-and-personal-information-by-inspecting-documents-presentations-or-workbooks"
  - title: "Word 中的修订 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/training/track-changes-in-word"
---

# 文档检查器与隐藏的修订信息

**无标记**仍会在文件中保存修订。Windows **文档检查器**按类别报告修订、批注、个人属性和隐藏内容。

1. Mac 在`审阅 > 保护 > 保护文档`的隐私项中查找**保存时从此文件中删除个人信息**。该设置的范围小于 Windows 文档检查器。

2. 要逐项处理修订，选`审阅 > 所有标记`再**接受**或**拒绝**，另行删除不需要的批注线程。已解决的批注仍保存在文件中。

![显示状态与实际存储内容](./assets/document-inspector.svg)

3. 在 Windows 发布副本中打开`文件 > 信息 > 检查问题 > 检查文档`。选检查类别，点**检查**。分开查看**文档属性和个人信息**与修订结果。

4. 只点目标类别旁的**全部删除**。“页眉、页脚和水印”也会移除可见的版式对象。用**重新检查**查看余下项目。
