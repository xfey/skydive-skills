---
name: acrobat-bates-numbering
title: "跨文件连续编排贝茨编号"
description: "按文件顺序，用统一位数、起始编号和前后缀生成页面标识。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["贝茨编号", "前缀", "后缀", "输出选项"]
sources:
  - title: "在 Acrobat Pro 中添加贝茨编号"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/edit-documents/apply-bates-numbering/add-bates.html"
  - title: "在 Acrobat Pro 中为现有文件名添加贝茨编号"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/edit-documents/apply-bates-numbering/bates-to-filenames.html"
  - title: "在 Acrobat Pro 中删除贝茨编号"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/edit-documents/apply-bates-numbering/remove-bates.html"
---

# 跨文件连续编排贝茨编号

按文件顺序，用统一位数、起始编号和前后缀生成页面标识。

1. 选`编辑 > 更多 > 贝茨编号 > 添加`。用**添加文件**加入 PDF、文件夹或已打开文件。先用**上移**、**下移**排好顺序，编号会跨文件连续递增。

2. 在**输出选项**设目标文件夹与文件命名。点**确定**，在**添加页眉和页脚**的六个框之一放置光标，点**插入 Bates 编号**。

![从 98 起 · 4 位 → AB-0098-X · 文件 A · 第 2 页 → AB-0099-X · 文件 B · 第 1 页 → AB-0100-X](./assets/bates-numbering.svg)

3. **数字位数**为 3–15，默认 6。设置**起始编号**后填写**前缀**和**后缀**，标点需一并输入，两者均避免使用 `#`。续编时从上一批末号加一开始。

4. 用最长的编号检查边距。要在文件名中加入编号范围，在**输出选项 > 添加到原始文件名**的**插入之前**或**插入之后**填入 `%BATES_NUMBER_KEY%`。要移除 Acrobat 添加的编号，选`编辑 > 更多 > 贝茨编号 > 移除`。
