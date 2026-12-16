---
name: wps-office-shared-encryption
title: "文档加密与修改权限"
description: "分别设置本地文件的打开与修改权限，应用或撤销密码。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS Office", "文档加密", "打开密码", "修改密码", "只读打开"]
sources:
  - title: "WPS演示文档加密功能使用指南"
    url: "https://help.wps.cn/c/slides-ksrm/2104502264273686530"
  - title: "WPS表格文档加密功能使用指南"
    url: "https://help.wps.cn/c/et-bjyxz/2104459957688193026"
  - title: "WPS文字文档加密功能使用指南"
    url: "https://help.wps.cn/c/docs-syypz/2118229163440123906"
  - title: "Guide to Document Encryption Feature in WPS Slides for Mac"
    url: "https://help.wps.com/c/wps-slides-quick-start/2079220550923386881-guide-to-document-encryption-feature-in-wps-slides-for-mac"
  - title: "More features in Encryption"
    url: "https://www.wps.com/academy/more-features-in-encryption/1862217/"
---

# 文档加密与修改权限

表格或文字中点 `文件 > 文档加密 > 密码加密`。Windows 演示可在 `文件 > 文档加密` 设置，Mac 演示也可从文件菜单进入演示偏好设置的安全选项。

1. 表格勾选 **打开权限密码** 后，查看内容前就需输入密码。至少输入 4 位，区分大小写，需再次确认。文字中对应 **打开文件密码**。

2. 只设 **编辑权限密码** 仍可查看，未取得修改权限时只能另存副本。文字中对应 **修改文件密码**。两项同时设置时，通过打开验证仅获得查看权限。

![打开密码 · 修改密码 · 只读打开](./assets/shared-encryption.svg)

3. 确认后按 `⌘S`（Windows `Ctrl+S`）保存。只想加密工作簿副本时，点 `文件 > 另存为 > 加密`，另取文件名。

4. 取消密码需先凭密码打开文件，在原窗口清空相应密码栏并再次保存。工作表保护与云文档共享权限还需分别设置。
