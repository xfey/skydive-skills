---
name: audacity-ffmpeg
title: "FFmpeg library detection and format support"
description: "Connect a compatible shared library to import additional media streams and export supported codecs."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["FFmpeg Library Version", "Import", "Export Audio"]
sources:
  - title: "Audacity Manual · Libraries Preferences"
    url: "https://manual.audacityteam.org/man/libraries_preferences.html"
  - title: "Audacity Manual · File Menu: Import"
    url: "https://manual.audacityteam.org/man/file_menu_import.html"
  - title: "Audacity Manual · Export Audio"
    url: "https://manual.audacityteam.org/man/file_export_dialog.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# FFmpeg library detection and format support

Audacity uses FFmpeg libraries for additional codecs. Installing only a command-line executable may leave these formats unavailable.

1. Open `Audacity > Preferences > Libraries` (**⌘,**) or `Edit > Preferences > Libraries` (**Ctrl+P** on Windows/Linux). Read `FFmpeg Library Version`.

2. Install an Audacity-compatible build for the application architecture and restart. On Linux the distribution may supply the libraries with its Audacity package.

3. If detection fails, click `Locate`. Browse to the libavformat shared library, typically .dylib on macOS, avformat DLL on Windows or .so on Linux.

![Media stream Container · FFmpeg library libavformat · Project audio Decoded samples](./assets/diagram.svg)

4. Use `File > Import > Audio` **⌘⇧I** (**Ctrl+Shift+I**) to decode a supported file into the project. With video containers only the audio is imported.

5. In `File > Export Audio`, open `Format` and choose an available FFmpeg-backed format such as M4A/AAC. Codec availability depends on the installed build.
