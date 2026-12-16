---
name: word-header-footer-links
title: "Header and footer inheritance across sections"
description: "Control first, odd and even variants independently and detach just one section’s header or footer."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Link to Previous", "Different First Page", "Odd and Even", "Same as Previous"]
sources:
  - title: "Link to previous | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/link-to-previous"
  - title: "Configure headers and footers for different sections of a Word document | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/configure-headers-and-footers-for-different-sections-of-a-word-document"
  - title: "How can I get a different header/footer on the second page?"
    url: "https://www.addbalance.com/word/headersfooters.htm"
---

# Header and footer inheritance across sections

**Link to Previous** connects matching types. An even-page footer can inherit only the preceding section’s even-page footer.

1. Insert `Layout > Breaks > Next Page` under Section Breaks. Double-click inside the new header. **Same as Previous** indicates shared content.

2. On **Header & Footer** choose **Different First Page** for this section or **Different Odd & Even Pages** for facing pages throughout the document. The first-page variant takes priority.

![Section 2 inherits each area separately](./assets/header-footer-links.svg)

3. Open the actual variant to edit, switch off **Link to Previous**, then replace its content. Use **Go to Footer** and repeat only if the footer must differ.

4. To isolate a middle section, detach the same variant in the following section too, before editing. Reconnecting replaces local content with the preceding version.
