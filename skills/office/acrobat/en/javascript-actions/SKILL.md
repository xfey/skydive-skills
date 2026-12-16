---
name: acrobat-javascript-actions
title: "JavaScript console, document scripts and event actions"
description: "Inspect an open PDF, define shared functions and bind scripts to document or field events."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["JavaScript", "Debugger", "Console", "Document actions"]
sources:
  - title: "Add debug JavaScript"
    url: "https://helpx.adobe.com/acrobat/using/add-debug-javascript.html"
  - title: "Keyboard shortcuts"
    url: "https://helpx.adobe.com/acrobat/desktop/get-started/preferences-and-settings/keyboard-shortcuts.html"
  - title: "Form fields general settings"
    url: "https://helpx.adobe.com/acrobat/desktop/work-with-pdf-forms/customize-form-fields/field-settings.html"
---

# JavaScript console, document scripts and event actions

Inspect an open PDF, define shared functions and bind scripts to document or field events.

1. Open `All tools > Use JavaScript > Debugger` with `⌘J` (Windows `Ctrl+J`). If unavailable, enable the debugger under **Preferences > JavaScript** and restart Acrobat. In Console select `this.numPages` and press `⌘Return` (Windows `Ctrl+Enter`) to inspect the active PDF.

2. Use **Document javascript strings** to add a named script such as `function pageTotal() { return this.numPages }`. Document scripts initialize when the PDF opens. A console expression alone is temporary.

![Console → this.numPages · Document script → Shared function · Mouse Up → Call function](./assets/javascript-actions.svg)

3. Choose **Document actions**, select an event such as before saving or after printing and click **Edit**. For a button use **Properties > Actions > Mouse Up > Run a JavaScript** and call `app.alert(String(pageTotal()))`.

4. Use **All javascript strings** to locate scripts and the debugger to inspect variables at a breakpoint. Save and reopen in desktop Acrobat to exercise initialization. Browser viewers may ignore Acrobat-specific events.
