---
name: indesign-hyperlinks
title: "Hyperlink sources and shared destinations"
description: "Create reusable link destinations, set PDF zoom and check navigation in both directions."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Hyperlinks", "Shared Destination", "Text Anchor", "PDF"]
sources:
  - title: "Create hyperlinks"
    url: "https://helpx.adobe.com/indesign/desktop/interactive-elements-and-forms/hyperlinks/create-hyperlinks.html"
  - title: "Manage hyperlinks"
    url: "https://helpx.adobe.com/indesign/desktop/interactive-elements-and-forms/hyperlinks/manage-hyperlinks.html"
  - title: "Adobe PDF export options in InDesign"
    url: "https://helpx.adobe.com/indesign/desktop/save-export-and-publish/save-and-export/adobe-pdf-export-options.html"
---

# Hyperlink sources and shared destinations

The source is a clickable range or object. Multiple sources can reuse one named destination.

1. **Create.** Select text or a frame and open `Window > Interactive > Hyperlinks`. Choose New Hyperlink. Set Link To to URL for a full web address or Email for a recipient and subject.

2. **Internal.** Use Page for a page and zoom setting. **Fit Width** fills the window horizontally, **Inherit Zoom** retains magnification. For a position that follows text, create a Text Anchor with New Hyperlink Destination first.

![Separate destinations · Each link stores a target · Shared destination · Edit one target for both links](./assets/hyperlinks.svg)

3. **Reuse.** Enable Shared Hyperlink Destination and select Shared Destination on subsequent links. Edit the shared target through Hyperlink Destination Options to change all references to it.

4. **Output.** Use Go To Source and Go To Destination in the panel. Character Style controls source text, PDF Appearance controls the clickable border. For Adobe PDF (Print) enable **Hyperlinks** in General.
