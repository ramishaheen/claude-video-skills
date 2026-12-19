---
name: video-studio
description: The front door for making any video with code. Picks the right tool among the installed video skills (lemo-opuscar, manim-video, pixelfx, librosa-audio, video-shotcraft, blender-mcp, react-three-rapier, plus Remotion) and runs the shared pipeline - brief, script, storyboard, build, sound, render, review. Use when someone asks for a video, reel, short, promo, explainer or animation without naming a tool, asks which tool fits, or asks how Claude makes videos.
---

# Video studio

## 1. Pick the tool (by what the picture is)

| The video is… | Use |
|---|---|
| A short film in a named visual style (watercolor, neon, oil paint, satellite, teardown…) | `lemo-opuscar` |
| Math, science, data, diagrams, equations, step-by-step explainers | `manim-video` |
| Pixel art effects, sprites, retro game juice | `pixelfx` |
| A product promo from a real website or app (screens, shot cards, sound design) | `video-shotcraft` |
| 3D scenes, product shots, logo reveals, environments | `blender-mcp` |
| 3D physics: falling, stacking, collisions, dominoes | `react-three-rapier` |
| Captions, motion graphics, templated reels, assembling everything | Remotion skills |
| Any shot with a person or one subject | `shot-framing` (always: where the eyes, the subject and the text go) |
| Anything synced to music or voice | `librosa-audio` (always, alongside the others) |

Combine freely: e.g. Manim shots + Blender logo reveal, assembled in Remotion, cut on librosa's beats.

## 2. The pipeline

1. **Brief** - one round of questions only: goal, audience, length, format (9:16 reel, 16:9, 1:1), language,
   voice/music, brand colours. Defaults if unsaid: 9:16, 30 fps, 30-60 s.
2. **Script** - the words (voice-over or on-screen), timed: about 2.5 words per second of speech.
3. **Storyboard** - a numbered shot list: duration, what's on screen, the motion, the sound, and the framing of
   each shot (centre, third or edge: see `framing.md` for the thirds grid and when to break it).
4. **Sound first** - pick or record the music/voice, run `librosa-audio`, snap shot lengths to the beats.
5. **Build** - each shot with its tool; render a still of every shot and look at it before rendering motion
   (with the thirds grid drawn on it when there is a person or a single subject).
6. **Assemble** - ffmpeg or Remotion: shots in order, music, voice, captions (burned in for reels).
7. **Review** - watch the start, every cut and the end; check text is readable on a phone, Arabic text is joined
   and right-to-left, and nothing is cut off at the edges (keep 10% safe margins on reels).
8. **Deliver** - `final.mp4` (H.264, yuv420p, AAC) plus a cover frame, and say where they are.

Never claim a render you didn't make; if a tool isn't installed or connected, say which and use another.
