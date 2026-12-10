---
name: manim-video
description: Make math, science, data and explainer animations in Python with Manim Community (github.com/ManimCommunity/manim) and render them to MP4. Use when someone wants an animated explanation, equations or graphs that draw themselves, a diagram that builds step by step, a chart that grows, a 3Blue1Brown-style lesson, or an animated title card, including Arabic or other right-to-left text on screen.
---

# Manim video

Manim draws every frame from Python code: shapes, text, equations, graphs, 3D. A scene is a class; `construct()`
plays animations in order; rendering writes an MP4.

## Setup (once)

1. Check: `python3 -c "import manim; print(manim.__version__)"` and `ffmpeg -version`.
2. Missing? `pip install manim` (needs Python 3.10+, ffmpeg, and on Linux `libcairo2-dev libpango1.0-dev`).
   `MathTex`/`Tex` also need LaTeX (`texlive`, or MiKTeX on Windows). Without LaTeX, use `Text` and `MarkupText`
   only. Report missing system packages to the person; don't install system software without their OK.

## Workflow

1. Write a one-line goal and a shot list (what appears, in what order, how long each beat is).
2. Write `scene.py`, one `Scene` subclass per shot; keep colours and fonts in constants at the top.
3. Preview fast: `manim -ql scene.py ShotName` (480p). Look at a still: `manim -ql -s scene.py ShotName`.
4. Final: `manim -qh scene.py ShotName` (1080p) or `-qk` (4K). Vertical reels:
   `manim -qh -r 1080,1920 scene.py ShotName`.
5. Join shots and add sound with ffmpeg: `ffmpeg -f concat -safe 0 -i list.txt -c copy out.mp4`, then
   `ffmpeg -i out.mp4 -i music.mp3 -shortest -c:v copy -c:a aac final.mp4`.

## Building blocks

- Animations: `Create`, `Write`, `FadeIn(shift=UP)`, `Transform`, `ReplacementTransform`, `GrowFromCenter`,
  `Indicate`, `Circumscribe`, `LaggedStart(*anims, lag_ratio=0.1)`, `mob.animate.shift(RIGHT).scale(1.2)`.
- Timing: `self.play(..., run_time=1.5, rate_func=smooth)`, `self.wait(0.5)`.
- Values that move: `ValueTracker` + `always_redraw(lambda: ...)`.
- Graphs: `Axes(...).plot(lambda x: ...)`, `BarChart`, `NumberLine`.
- Camera moves: subclass `MovingCameraScene`, then `self.camera.frame.animate.scale(0.5).move_to(mob)`.
- 3D: `ThreeDScene`, `self.set_camera_orientation(phi=70*DEGREES, theta=30*DEGREES)`.

## Arabic and right-to-left text

Use `MarkupText("مرحبا", font="Noto Sans Arabic")`. Plain `Text` shapes pure Arabic fine but drops or scrambles
parts of lines that mix Arabic with English words or digits ("افتح Claude Code", "99 ستايل"); `MarkupText` keeps
them whole and in the right order (escape `&`, `<`, `>`). Install an Arabic font first (Noto Naskh
Arabic, Cairo, Tajawal or Amiri) and check a still: if letters show unjoined or reversed, the font is missing or
the text went through a path without shaping. Avoid putting Arabic inside `MathTex`.

## Sync to music

Get beat times with the `librosa-audio` skill, then place `self.wait()` gaps so cuts and hits land on beats.
