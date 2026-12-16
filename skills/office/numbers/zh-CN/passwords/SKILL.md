---
name: numbers-passwords
title: "电子表格密码、触控 ID 与导出密码"
description: "控制文件打开权限，决定导出副本是否沿用原密码。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["设定密码", "触控 ID", "更改密码"]
sources:
  - title: "在 Mac 上使用密码保护 Numbers 电子表格 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan42502bf11/mac"
  - title: "在 Mac 上的 Numbers 表格中导出为其他文件格式 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan3b922d4ad/mac"
---

# 电子表格密码、触控 ID 与导出密码

控制文件打开权限，决定导出副本是否沿用原密码。

1. 选取`文件 > 设定密码`，输入并验证密码，再点按**设定密码**。一份电子表格只有一个打开密码。Numbers 表格无法恢复遗忘的密码。

2. 若有**在我的钥匙串中记住此密码**选项，可启用以方便本机访问。在已录入指纹的 Mac 上，可在 Numbers 表格设置中启用**使用触控 ID**。

3. 选取`文件 > 更改密码`来更换密码。若要移除，在该对话框输入旧密码并点按**移除密码**。

![原件 → 1 个密码 → 打开 · Mac → 触控 ID → 本机解锁 · PDF · Excel → 沿用 → 更改 · 移除](./assets/diagram.svg)

4. 更改共享文件的密码会替换参与者原来使用的密码。共享权限与打开密码相互独立，受邀编辑者仍需知道当前密码。

5. PDF 和 Excel 导出副本会沿用保护。在导出对话框中保留**需要密码才能打开**，选取**更改密码**单独设定密码，或取消选择以导出无密码副本。
