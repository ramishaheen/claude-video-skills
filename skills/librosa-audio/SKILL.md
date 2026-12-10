---
name: librosa-audio
description: Analyse music and voice for video work with librosa (github.com/librosa/librosa) - beats, tempo, onsets, loudness, sections, pitch - and turn them into cut lists, beat-synced timings and audio-reactive animation data. Use when someone wants edits or animations synced to music, cuts on the beat, a waveform or spectrum visualiser, captions timed to speech pauses, the BPM or key of a track, or to find the drop or the quiet part of a song.
---

# Librosa audio for video

librosa reads audio and measures it. For video, its job is to answer "when": when the beats fall, when the energy
rises, where the sections change, so cuts and motion follow the sound.

## Setup (once)

`python3 -c "import librosa"`; if missing, `pip install librosa soundfile`. ffmpeg lets it read MP3/M4A/MP4.

## Recipes (write each into a script file and run it; print JSON)

```python
import librosa, numpy as np, json, sys
y, sr = librosa.load(sys.argv[1], sr=22050, mono=True)
dur = librosa.get_duration(y=y, sr=sr)
tempo, beats = librosa.beat.beat_track(y=y, sr=sr, units="time")       # beat times (s)
onsets = librosa.onset.onset_detect(y=y, sr=sr, units="time")           # hits / transients
rms = librosa.feature.rms(y=y)[0]                                        # loudness per frame
t = librosa.times_like(rms, sr=sr)
loud = (rms - rms.min()) / (np.ptp(rms) or 1)                            # 0..1 energy curve
bounds = librosa.segment.agglomerative(librosa.feature.chroma_cqt(y=y, sr=sr), 6)
sections = librosa.frames_to_time(bounds, sr=sr)                         # rough verse/chorus edges
print(json.dumps({"duration": dur, "bpm": float(np.atleast_1d(tempo)[0]),
                  "beats": beats.round(3).tolist(), "onsets": onsets.round(3).tolist(),
                  "sections": sections.round(2).tolist()}))
```

- **Cut list:** take every beat (or every 2nd/4th for calmer edits) as a cut point; snap shot lengths to them.
- **The drop:** the largest rise in the smoothed `loud` curve; put the reveal there.
- **Audio-reactive animation:** sample `loud` at the video frame rate
  (`np.interp(np.arange(0, dur, 1/30), t, loud)`) and save as JSON for Manim, Remotion, three.js or Blender.
- **Speech pauses for captions:** `librosa.effects.split(y, top_db=30)` gives the voiced intervals.
- **Key / pitch:** `librosa.feature.chroma_cqt` (key), `librosa.pyin` (melody of a voice or instrument).

## Hand-off

Write `audio.json` beside the video project; the animation tool reads it. Always say which file the numbers came
from and its duration, and check the final render's sync by eye at the first beat and the drop.
