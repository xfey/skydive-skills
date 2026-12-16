---
name: lightroom-classic-print-color
title: "Print Job resolution, sharpening and ICC management"
description: "Print Job determines resampling, media sharpening and which component converts colors for the printer."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Print Job", "ICC", "Resolution", "Print Sharpening"]
sources:
  - title: "Work with print job options and settings in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/print-photos/print-job-options-settings.html"
  - title: "How to manage color in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/workspace/color-management.html"
  - title: "Develop module options in Photoshop Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/develop-module-options.html"
  - title: "How do I print a 4\" x 6\" photo from Classic? | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/print-from-classic/"
---

# Print Job resolution, sharpening and ICC management

**Print > Print Job > Print To** selects **Printer** or **JPEG File**. Disable **Draft Mode Printing** for final output so the job uses full-resolution data.

1. Set **Print Resolution** in pixels per inch. A 10-inch edge at 300 ppi needs 3000 pixels. Uncheck the option to use the photo’s native resolution at the chosen size.
2. Choose **Print Sharpening** and match **Media Type** to matte or glossy paper. Start at Standard. This sharpening follows Develop sharpening and layout scaling.

![Proof copy · Paper ICC · Driver color off](./assets/controls.svg)

3. For Lightroom-managed color, choose **Color Management > Profile > Other**, enable the exact paper ICC and match proofing Intent. Disable color correction in the printer driver.
4. Alternatively select **Managed by Printer** and let the driver convert colors once. In either workflow match driver media and paper size to the loaded stock.
