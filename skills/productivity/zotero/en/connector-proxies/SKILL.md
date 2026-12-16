---
name: zotero-connector-proxies
title: "Institutional proxy rules in Zotero Connector"
description: "Associate publisher hosts with an institutional proxy and remove outdated redirects."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Proxies", "Configured Proxies", "Hostname"]
sources:
  - title: "Zotero · Zotero Connector Preferences"
    url: "https://www.zotero.org/support/connector_preferences"
  - title: "Zotero · Why can’t I access a proxied site when the Zotero Connector is enabled?"
    url: "https://www.zotero.org/support/kb/proxy_troubleshooting"
  - title: "Zotero 8 · en-US · preferences.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/preferences.dtd"
---

# Institutional proxy rules in Zotero Connector

Right-click the Connector button and open **Options** in Chrome or **Preferences** in Firefox. Select **Proxies**. Safari lacks Connector proxy redirection.

1. Follow a database link from your library’s own portal. Accept the detected proxy only if the host belongs to the institution or its provider.

2. In **Configured Proxies**, select the rule and review its hostnames. For a multi-site scheme, `%h` represents the destination host. Keep the institution’s actual URL structure.

![Publisher host → Match rule · Proxy URL → Campus sign-in · No match → Direct access](./assets/connector-proxies.svg)

3. **Enable proxy redirection** sends matching visits through that proxy. Turn on the notification to identify the rule responsible for an unexpected login page.

4. Untick redirection for a temporary bypass. To retire a proxy permanently, select it and press **−**. This leaves saved items intact.
