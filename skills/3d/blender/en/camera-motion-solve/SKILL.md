---
name: blender-camera-motion-solve
title: "Solve a moving camera and align the floor"
description: "Track parallax across depths, refine the camera solution and define a measured ground plane for CG inserts."
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["motion tracking", "Movie Clip Editor", "camera solve", "parallax"]
sources:
  - title: "Blender 4.5 · Solve"
    url: "https://docs.blender.org/manual/en/4.5/movie_clip/tracking/clip/toolbar/solve.html"
  - title: "Blender 4.5 · Track"
    url: "https://docs.blender.org/manual/en/4.5/movie_clip/tracking/clip/toolbar/track.html"
---

# Solve a moving camera and align the floor

Use a translating shot of a static set. For a pure pan the Tripod solver can recover rotation but has no baseline for true depth.

1. In the Movie Clip Editor load the shot, choose **Set Scene Frames** and match scene fps. Set camera sensor width and focal length from the shot when known.
2. Use **Ctrl+click** on distinct stationary corners across the frame. Select all markers with **A** and track forward with **Ctrl+T**. Aim for **12–20** well-spread tracks with at least eight common to the solve pair.
3. Include near and distant features. In **Solve** choose keyframes A and B with clear parallax and overlapping tracks, or enable automatic keyframe selection. Leave **Tripod** off.

![Matched markers · Frame A · Frame B · near shifts more](./assets/setup-parallax.svg)

4. Run **Solve Camera Motion**. Check drifting tracks and high reprojection errors with **Clean Tracks → Select**. Repair or shorten bad segments and solve again. Refine focal length if the estimate is uncertain.
5. Select three non-collinear solved floor points and choose **Floor** in **Orientation**. Use one point for **Set Origin**, then two along a known line for **Set X Axis**.
6. Select two points of known separation, enter **Distance** and click **Set Scale**. Run **Setup Tracking Scene** and scrub a test plane against the floor to spot slipping.

![Ground reference · Three points · floor · Two points · scale](./assets/result-ground.svg)
