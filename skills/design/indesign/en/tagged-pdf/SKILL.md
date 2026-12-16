---
name: indesign-tagged-pdf
title: "Articles, export tagging and accessible PDF order"
description: "Define reading order, map paragraph roles and attach alternative text before tagged PDF export."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Articles", "Export Tagging", "Alt Text", "Create Tagged PDF"]
sources:
  - title: "Set reading order"
    url: "https://helpx.adobe.com/indesign/desktop/interactive-elements-and-forms/forms-and-pdfs/set-reading-order.html"
  - title: "Map styles to export tags"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/text-styles/map-styles-to-export-tags.html"
  - title: "Apply object export options"
    url: "https://helpx.adobe.com/indesign/desktop/add-graphics-and-media/manage-frames-and-objects/apply-object-export-options.html"
  - title: "Use tags to create accessible PDFs"
    url: "https://helpx.adobe.com/indesign/desktop/interactive-elements-and-forms/forms-and-pdfs/use-tags-for-accessible-pdfs.html"
---

# Articles, export tagging and accessible PDF order

Article order describes reading sequence independently of the objects’ visual positions and stacking order.

1. **Order.** Select objects and open `Window > Articles > New Article`. Enable Include When Exporting. Drag entries into reading order. Within a threaded story the text follows the frame thread.

2. **Structure.** Choose **Use for Tagging Order in Tagged PDF** from the Articles panel menu. Edit `Paragraph Style Options > Export Tagging > PDF`. Map heading levels to H1, H2 and body text to P.

![Page layout · Visual position and article sequence · PDF tag order · H1 → P → Figure with alt text](./assets/tagged-pdf.svg)

3. **Images.** Select the graphic frame and open `Object > Object Export Options > Alt Text`. Choose custom text or an XMP source. Under Tagged PDF mark decorative objects as Artifact to omit them from logical reading order.

4. **Export.** In `File > Export > Adobe PDF (Print)` enable Create Tagged PDF. Enable Bookmarks and Hyperlinks separately for navigation. Inspect the exported tag hierarchy and figure descriptions in Acrobat’s Tags panel.
