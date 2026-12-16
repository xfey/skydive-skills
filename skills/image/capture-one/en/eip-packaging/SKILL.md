---
name: capture-one-eip-packaging
title: "Pack and unpack Enhanced Image Packages"
description: "EIP bundles an editable RAW, adjustments and associated profiles for transport between Capture One installations."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["EIP", "Enhanced Image Package", "Pack as EIP", "Session"]
sources:
  - title: "Enhanced Image Package (EIP) overview"
    url: "https://support.captureone.com/hc/en-us/articles/360002478617-Enhanced-Image-Package-EIP-overview"
  - title: "Pack and Unpack EIP files"
    url: "https://support.captureone.com/hc/en-us/articles/360002478817-Pack-and-Unpack-EIP-files"
  - title: "Importing and exporting EIPs"
    url: "https://support.captureone.com/hc/en-us/articles/360002482478-Importing-and-exporting-EIPs"
---

# Pack and unpack Enhanced Image Packages

EIP bundles an editable RAW, adjustments and associated profiles for transport between Capture One installations.

1. In a **Session**, select a supported camera RAW. JPEG, TIFF and ordinary DNG files are excluded. iPhone DNG support was added in 16.5.6.

2. Choose **Image > Pack as EIP**. Capture One moves the settings file into the package and includes associated ICC and LCC data. The RAW sensor data is retained.

![Components (RAW · settings · ICC) · Pack as EIP (One package) · Unpack (RAW and settings)](./assets/controls.svg)

3. On import enable **Adjustments > Include Existing Adjustments** to read the edits. In a Catalog an EIP can be read, but in-place packing and unpacking require a Session.

4. To return to separate files select the package and choose **Image > Unpack EIP**. Use an export recipe instead when the recipient needs a rendered JPEG or TIFF.
