---
name: libreoffice-writer-page-numbers
title: "Headers, footers and page numbering"
description: "Control shared header text and restart a page sequence at a styled break."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "Header", "Footer", "Page Number"]
sources:
  - title: "Defining Different Headers and Footers"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/guide/header_pagestyles.html"
  - title: "Page Numbers"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/guide/pagenumbers.html"
  - title: "Creating and Applying Page Styles"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/guide/pagestyles.html"
---

# Headers, footers and page numbering

Use `Insert > Header and Footer > Footer` and choose the target page style. The same principle applies to headers.

1. Pages of that style share content. In `Format > Page Style`, adjust first-page or left/right sharing for variants within the style.

2. Click in the footer and choose `Insert > Field > Page Number`. Add the page count field separately for a total.

![Opening style · Page break · Body style](./assets/writer-page-numbers.svg)

3. To restart at 1, use `Insert > More Breaks > Manual Break`, choose a page style for the new page and enable the page number change.

4. Set Roman or Arabic formatting in the page style. A field offset refers to another page and can produce an empty result at the boundary.
