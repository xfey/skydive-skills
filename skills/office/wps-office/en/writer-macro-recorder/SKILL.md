---
name: wps-office-writer-macro-recorder
title: "Macro recording, scope and JS versus VBA"
description: "Record a repeatable Writer command sequence and choose a compatible macro environment."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Writer", "Record New Macro", "JS", "VBA", "Current document"]
sources:
  - title: "Guide to Using the Record New Macro Feature in WPS Docs for Mac"
    url: "https://help.wps.com/c/wps-docs-editing-collaboration/2103063654097866753-guide-to-using-the-record-new-macro-feature-in-wps-docs-for-mac"
  - title: "WPS Docs Record New Macro Feature User Guide"
    url: "https://help.wps.com/c/wps-docs-editing-collaboration/2104742022862196737-wps-docs-record-new-macro-feature-user-guide"
  - title: "Guide to Switching Between VB Macro/JS Macro Environments"
    url: "https://help.wps.com/c/wps-docs-editing-collaboration/2104741996777820161-guide-to-switching-between-vb-macro-js-macro-environments"
---

# Macro recording, scope and JS versus VBA

In Writer open `Tools > Developer Tools > Record New Macro` (Windows also uses **Developer**). WPS supports JS macros on Mac and Windows. VBA recording requires the Windows VBA plug-in.

1. Start the name with a letter and use only letters, digits and underscores. Choose the current document for local scope or all documents for wider availability.

2. Confirm, perform the formatting commands and choose **Stop Recording**. Selection changes made during recording can affect where playback applies formatting.

![JS · VBA · Current document](./assets/writer-macro-recorder.svg)

3. Open **Run Macro**, select the recorded name and choose **Edit** to inspect the recorded actions. Use a macro-capable document format such as DOCM for embedded Writer macros.

4. On Windows `File > Options > View > Default JS Development Environment` takes effect after restarting WPS. Switching the editor does not translate VBA into JS.
