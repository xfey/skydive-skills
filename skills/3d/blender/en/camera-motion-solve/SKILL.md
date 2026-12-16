---
name: blender-camera-motion-solve
title: "Camera motion solving, reprojection error and scene orientation"
description: "Track parallax across depths, refine the camera solution and define a measured ground plane for CG inserts."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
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

# Camera motion solving, reprojection error and scene orientation

Use a translating shot of a static set. For a pure pan the Tripod solver can recover rotation but has no baseline for true depth.

- In the Movie Clip Editor load the shot, choose **Set Scene Frames** and match scene fps. Set camera sensor width and focal length from the shot when known.

- Use **Ctrl+click** on distinct stationary corners across the frame. Select all markers with **A** and track forward with **Ctrl+T**. Aim for **12–20** well-spread tracks with at least eight common to the solve pair.

- Include near and distant features. In **Solve** choose keyframes A and B with clear parallax and overlapping tracks, or enable automatic keyframe selection. Leave **Tripod** off.

![Matched markers · Frame A · Frame B · near shifts more](./assets/setup-parallax.svg)

- In `Movie Clip Editor → Solve` run **Solve Camera Motion** or search with **F3**. Use **Clean Tracks → Select** to isolate high errors. Repair drifting segments before refining focal length and solving again.

- Select three non-collinear solved floor points and choose **Floor** in **Orientation**. Use one point for **Set Origin**, then two along a known line for **Set X Axis**.

- Select two points of known separation, enter **Distance** and click **Set Scale**. **Setup Tracking Scene** creates the camera and compositing setup from the solve.

![Ground reference · Three points · floor · Two points · scale](./assets/result-ground.svg)
