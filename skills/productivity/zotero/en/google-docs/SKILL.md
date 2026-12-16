---
name: zotero-google-docs
title: "Google Docs authorization and linked citations"
description: "Use the Connector menu, resolve disconnected links and preserve live citations during collaboration."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Google Docs", "Zotero Connector", "Relink Citation"]
sources:
  - title: "Zotero · Using Zotero with Google Docs"
    url: "https://www.zotero.org/support/google_docs"
  - title: "Zotero · Word Processor Plugins"
    url: "https://www.zotero.org/support/word_processor_integration"
  - title: "Zotero 8 · en-US · connector.json"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/connector.json"
---

# Google Docs authorization and linked citations

Open the document in a browser with Zotero Connector enabled and keep desktop Zotero running. Use **Zotero > Add/Edit Citation** in Google Docs.

1. At first authorization choose the Google account with editing access to the document. The account used for Zotero syncing is independent.

2. Select the source in Zotero’s dialog, click the bubble for page details and confirm. **Zotero > Preferences** changes the document style. **Add/Edit Bibliography** inserts the reference list.

![Connector → Zotero menu · Desktop Zotero → Library picker · Refresh → Updated bibliography](./assets/google-docs.svg)

3. Collaborators moving or editing citations should use the Connector. If Zotero reports a disconnected citation, use **Relink Citation**, choose the correct record and run **Refresh**.

4. For a static download use **File > Make a copy…** and **Zotero > Unlink Citations** in the copy. Downloading a live document directly can expose zotero.org citation links.
