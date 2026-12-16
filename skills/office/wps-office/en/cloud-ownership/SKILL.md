---
name: wps-office-cloud-ownership
title: "Document ownership transfer and acceptance"
description: "Choose direct contact transfer or a link requiring recipient confirmation."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Cloud", "Current owner", "Link transfer", "Confirmed"]
sources:
  - title: "Guide to Using Document Ownership Transfer Feature in WPS Cloud"
    url: "https://help.wps.com/c/wps-cloud-services-collaborative-editing/2089519119079391233-guide-to-using-document-ownership-transfer-feature-in-wps-cloud"
  - title: "Guide to Using Manage Collaborators Feature in WPS Cloud"
    url: "https://help.wps.com/c/wps-cloud-services-file-sharing/2089519898318159874-guide-to-using-manage-collaborators-feature-in-wps-cloud"
---

# Document ownership transfer and acceptance

As the WPS cloud document owner open `Share > Advanced Settings > Transfer Document Ownership`. Chinese releases place this under **权限设置**.

1. Choose **Select Contact to Transfer** to identify the receiving account in the address book. Direct transfer takes effect without a separate acceptance step.

2. Choose **Transfer via Link** to generate an acceptance link. Creating the link alone leaves the transfer pending until the recipient confirms.

![Current owner · Link transfer · Confirmed](./assets/cloud-ownership.svg)

3. After acceptance the recipient controls ownership-level settings. Inspect the collaborator list to see the former owner’s remaining role.

4. For ordinary coauthoring assign edit access in **Manage Collaborators**. That permission can be changed without transferring control of the file.
