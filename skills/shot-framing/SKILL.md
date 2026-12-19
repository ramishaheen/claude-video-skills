---
name: shot-framing
description: Frame every shot on the thirds grid and break it on purpose. Use for any video, reel, avatar or talking-head clip, product shot or cover frame with a person or a single subject - when writing the storyboard, writing a prompt for a generated person, placing titles and cards, reframing a clip, or reviewing stills before a render.
---

# Shot framing: the thirds grid

Apply this to every video without being asked. Each shot in the storyboard gets a framing (centre, third or edge)
and a reason; each still is checked with `grid.sh` before the motion is rendered.

## The grid

Two vertical and two horizontal lines split the frame into nine equal boxes. Viewers look at the four points where
the lines cross before they look at the centre, so that is where the important thing goes.

| Format | Vertical lines (x) | Horizontal lines (y) |
|---|---|---|
| 9:16 reel, 1080x1920 | 360, 720 | 640, 1280 |
| 16:9, 1920x1080 | 640, 1280 | 360, 720 |
| 1:1, 1080x1080 | 360, 720 | 360, 720 |

## Rules

1. **Eyes on the upper line.** In a reel the eyes sit near y = 640 (a third of the way down), not in the middle and
   not pushed against the top edge.
2. **Room in front of the look.** A person looking or turned to one side sits on the opposite vertical line, with
   the empty two thirds in the direction of the look. The same goes for movement: leave space ahead of it.
3. **The empty space is for the graphics.** Titles, fact cards and captions go in the free two thirds or on the
   lower line (y = 1280), never over the eyes or the mouth.
4. **One strong point per shot.** Put the subject on one crossing and the text on another; don't fill all four.

## Breaking it on purpose

| Framing | It says | Use it for |
|---|---|---|
| Dead centre, symmetric | Authority, certainty, a direct address | The hook, the one-line takeaway, the close |
| On a third with room ahead | Natural, conversational | Most of the explanation |
| Pushed to the edge, little room ahead | Isolation, tension, something is wrong | The problem, the myth, the risk |

Change the framing when the meaning changes, not at random. A reel that goes centre (hook) -> third (explanation)
-> edge (problem) -> centre (takeaway) reads as edited on purpose.

## Applying it

- **Generated people (Higgsfield and similar):** say the framing in the prompt, e.g. "medium close-up, subject on the
  left third of the frame, eyes on the upper third line, looking slightly towards the empty right side, clean
  background on the right for graphics". For a centred shot say "centred, symmetric, eyes on the upper third line".
- **Reframing an existing clip:** crop and move it with ffmpeg so the eyes land on the upper line, e.g. a 720x1280
  clip scaled to 1.15x and shifted: `scale=iw*1.15:-2,crop=1080:1920:X:Y`.
- **Manim / Remotion graphics:** place cards on the lines, not at arbitrary heights. In a 9x16-unit Manim frame the
  horizontal lines are at y = +2.67 and y = -2.67, the vertical ones at x = -1.5 and x = +1.5.
- **Cover frame:** face on an upper crossing, the title on the opposite side.

## Check before rendering

Draw the grid on a still of every shot and look at it:

```sh
sh grid.sh shot.mp4 grid.png 3      # video, output picture, second to check (default 1)
sh grid.sh cover.png grid.png       # works on a picture too
```

Pass when: the eyes are within about 5% of the upper line, there is room in front of the look, and no text covers
the face.
