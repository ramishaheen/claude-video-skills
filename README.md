# Claude Video Skills 🎬

8 skills that turn Claude Code into a video studio: everything is made in code.
٨ skills بتحوّل Claude Code لاستوديو فيديو، وكل شي بنعمل بالكود.

▶ Demo: [`demo/claude-video-skills-reel.mp4`](demo/claude-video-skills-reel.mp4) · cover: [`demo/claude-video-skills-cover.png`](demo/claude-video-skills-cover.png) (made with these skills: Manim + Librosa; source in [`example-reel/`](example-reel/))

| Skill | Built on | What it does |
|---|---|---|
| `video-studio` | — | Front door: picks the tool, runs brief → script → storyboard → sound → build → render → review |
| `shot-framing` | — | Thirds grid for every shot: eyes on the upper line, room ahead of the look, when to centre or push to the edge |
| `lemo-opuscar` | [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) | 99 film styles made in code (upstream skill) |
| `manim-video` | [ManimCommunity/manim](https://github.com/ManimCommunity/manim) | Explainers, math, data; Arabic text tips |
| `pixelfx` | [patch-gg/pixelfx](https://github.com/patch-gg/pixelfx) | 244 pixel-art effects (upstream skill) |
| `librosa-audio` | [librosa/librosa](https://github.com/librosa/librosa) | Beats, BPM, drops → cuts synced to music |
| `video-shotcraft` | [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | Cinematic product promos (cloned by `install.sh`) |
| `blender-mcp` | [ahujasid/blender-mcp](https://github.com/ahujasid/blender-mcp) | Claude drives Blender for 3D scenes and renders |
| `react-three-rapier` | [pmndrs/react-three-rapier](https://github.com/pmndrs/react-three-rapier) | 3D physics shots, recorded to video |

## Install / التسطيب

**Option 1 — script (all 8 skills + Manim and Librosa):**
```sh
git clone https://github.com/ramishaheen/claude-video-skills
cd claude-video-skills && sh install.sh
```
On Windows run it in Git Bash. Then restart Claude Code.

**Option 2 — Claude Code plugin (7 skills; Video Shotcraft separately):**
```sh
claude plugin marketplace add ramishaheen/claude-video-skills
claude plugin install video-skills@claude-video-skills
npx skills add Vincentwei1021/video-shotcraft
```

**Option 3 — the easy way:** open Claude Code, paste this repo's link and say «سطّبه وجهّزه للشغل».

Blender MCP also needs Blender installed, then `uvx mcp-for-blender setup`.

## Try / جرّب
- «اعملي ريل 30 ثانية بشرح كيف بشتغل الذكاء الاصطناعي»
- "Make a 45-second watercolor film about my family's coffee farm"
- "Cut these clips on the beat of song.mp3"

## Licences
Original files: MIT. `skills/lemo-opuscar` keeps its own licence (SKILL.md CC BY-NC 4.0, scripts MIT) and
`skills/pixelfx` is MIT; see each folder's NOTICE.md. The tools themselves are installed from their own repos.
