---
name: wps-office-pdf-compression
title: "PDF compression and image quality"
description: "Choose a document-wide compression level and distinguish selected image optimization."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS PDF", "Original", "Compress", "Inspect"]
sources:
  - title: "Guide to Using File Compression Feature in WPS PDF for Mac"
    url: "https://help.wps.com/c/wps-pdf-page-design/2082271753026220034-guide-to-using-file-compression-feature-in-wps-pdf-for-mac"
  - title: "Guide to Using File Compression Feature in WPS PDF"
    url: "https://help.wps.com/c/wps-pdf-page-design/2080534350080004097-guide-to-using-file-compression-feature-in-wps-pdf"
  - title: "Guide to Using Compress Image Feature in WPS PDF"
    url: "https://help.wps.com/c/wps-pdf-editing-collaboration/2080534311400132609-guide-to-using-compress-image-feature-in-wps-pdf"
  - title: "如何压缩PDF"
    url: "https://help.wps.cn/c/pdf-cjwt/2114536021823053826"
---

# PDF compression and image quality

On Mac or Windows open `Tools > Compress` in WPS PDF. Some Chinese ribbons use `开始 > 文件压缩`. The compressor requires membership.

1. Choose the compression level. Stronger settings reduce image detail and usually benefit photo-heavy scans more than text-only PDFs.

2. For embedded images use `Picture Editing > Compress Image > Specify Resolution`. Choose 150 dpi for screen use and tick only the pictures to compress.

![Original · Compress · Inspect](./assets/pdf-compression.svg)

3. Set a separate output folder and choose **Start Compression**. Compare file size against the original at equal page count.

4. Inspect small type and thin strokes at the same zoom. If details disappear, compress the original again with a milder setting to avoid compounding loss.
