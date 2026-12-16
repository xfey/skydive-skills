---
name: zotero-connector-proxies
title: "Connector 的机构代理规则"
description: "将出版商域名关联至机构代理，停用或删除过期重定向。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["代理", "代理配置", "域名"]
sources:
  - title: "Zotero · Zotero Connector Preferences"
    url: "https://www.zotero.org/support/connector_preferences"
  - title: "Zotero · Why can’t I access a proxied site when the Zotero Connector is enabled?"
    url: "https://www.zotero.org/support/kb/proxy_troubleshooting"
  - title: "Zotero 8 · zh-CN · preferences.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/preferences.dtd"
---

# Connector 的机构代理规则

右击 Connector 按钮，Chrome 进入**选项**，Firefox 进入**首选项**，打开**代理**。Safari 的 Connector 不支持代理重定向。

1. 从所在图书馆的门户进入数据库。仅在代理主机确属该机构或其服务商时接受识别出的代理。

2. 在**代理配置**中选中规则，核对域名列表。多站点规则中的 `%h` 代表目标主机，网址结构按机构实际配置填写。

![出版商域名 → 匹配规则 · 代理网址 → 机构登录 · 未匹配 → 直接访问](./assets/connector-proxies.svg)

3. **启用代理重定向**后，匹配的访问会经代理转接。开启**通过代理重定向时显示通知**可查明意外登录页由哪条规则引起。

4. 临时直连可取消勾选重定向。永久移除旧代理时选中它并点 **−**，已保存的条目不受影响。
