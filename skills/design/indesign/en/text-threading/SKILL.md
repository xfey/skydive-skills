---
name: indesign-text-threading
title: "Threaded frames, overset text and Story Editor"
description: "Trace text direction, insert frames into an existing thread and edit hidden overflow."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Text Threads", "In Port", "Out Port", "Overset Text", "Story Editor"]
sources:
  - title: "Thread text frames"
    url: "https://helpx.adobe.com/indesign/desktop/add-and-manage-text/add-and-import-text/thread-text-frames.html"
  - title: "Open and use Story Editor"
    url: "https://helpx.adobe.com/indesign/desktop/add-and-manage-text/add-and-manage-text-frames/open-and-use-story-editor.html"
  - title: "View or show hidden characters"
    url: "https://helpx.adobe.com/indesign/desktop/language-and-proofing/glyphs-characters-and-expressions/view-or-show-hidden-characters.html"
---

# Threaded frames, overset text and Story Editor

One thread carries a continuous story. Empty ports mark the ends, arrows show connections and a red plus marks overset.

1. **Trace.** Use Selection (`V`) and `View > Extras > Show Text Threads`. Read from the upper-left in port to the lower-right out port of a horizontal text frame.

2. **Extend.** Click the out port to load the text cursor. Click an empty frame or drag a new one. Starting at a linked out port inserts the new frame before the next frame in the chain.

![Linked ports · Out port feeds the next in port · Overset · Red plus · text remains unplaced](./assets/text-threading.svg)

3. **Break.** Double-click a linked port to sever that connection. Downstream frames empty and their text becomes overset upstream. Deleting a middle frame instead reflows text through the remaining thread.

4. **Inspect.** Click in the story and press `⌘Y` (`Ctrl+Y`) for `Edit > Edit in Story Editor`. Text beyond the overset boundary stays editable. `⌘⌥I` (`Ctrl+Alt+I`) reveals hidden characters. Toggle back to layout and enlarge the frame or extend the thread for output.
