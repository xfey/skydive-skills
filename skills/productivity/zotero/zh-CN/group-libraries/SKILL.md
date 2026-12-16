---
name: zotero-group-libraries
title: "群组成员、角色与文件权限"
description: "选择群组可见性，分别设置文献与文件权限，明确存储配额归属。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["新建群组", "文库编辑权限", "文件编辑权限"]
sources:
  - title: "Zotero 7.0.30 · Desktop menus"
    url: "https://github.com/zotero/zotero/blob/7.0.30/chrome/content/zotero/zoteroPane.xhtml"
  - title: "Zotero 8.0 · Desktop menus"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/content/zotero/zoteroPane.xhtml"
  - title: "Zotero · Zotero Groups"
    url: "https://www.zotero.org/support/groups"
  - title: "Zotero · Syncing"
    url: "https://www.zotero.org/support/sync"
  - title: "Zotero 8 · zh-CN · zotero.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/zotero.dtd"
---

# 群组成员、角色与文件权限

8 中选**文件 > 新建群组…**，7 中选**文件 > 新建文献库 > 新建群组…**。在 zotero.org 完成创建。同步后群组与**我的文库**分开显示。跨文库拖放会生成独立副本。

1. **Public, Open Membership** 公开且可自由加入，不能共享文件。**Public, Closed Membership** 主页公开，加入需邀请或批准。**Private** 私密群组不会出现在公开搜索中。

2. 在群组网站的 **Library Settings** 分别用 **Library Reading** 控制可见范围，**Library Editing** 控制条目修改，**File Editing** 控制文件操作权限。

![公开开放加入 → 不共享文件 · 公开受限加入 → 可启用文件 · 私密 → 仅限成员](./assets/group-libraries.svg)

3. 普通成员按上述权限操作。管理员管理成员、角色与设置。所有者另可转让所有权或删除群组。

4. 群组附件使用所有者的 Zotero 云存储配额。启用文件共享的群组应使用存储副本。个人 WebDAV 和本地链接路径均不能提供群组附件。
