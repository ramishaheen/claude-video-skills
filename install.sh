#!/bin/sh
# Installs the 9 video skills into ~/.claude/skills (Claude Code) and the Python/Node tools they use.
# Run from this folder:  sh install.sh
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
SK="$HOME/.claude/skills"
mkdir -p "$SK"

echo "1/4 Copying skills..."
for s in "$HERE"/skills/*/; do
  name=$(basename "$s"); rm -rf "$SK/$name"; cp -R "$s" "$SK/$name"; echo "   + $name"
done

echo "2/4 Video Shotcraft (the whole repo is the skill)..."
if [ -d "$SK/video-shotcraft/.git" ]; then git -C "$SK/video-shotcraft" pull -q
else git clone -q --depth 1 https://github.com/Vincentwei1021/video-shotcraft "$SK/video-shotcraft"; fi
echo "   + video-shotcraft"

echo "3/4 Python tools (Manim, Librosa)..."
python3 -m pip install -q --upgrade manim librosa soundfile || {
  echo "   pip failed; trying an isolated env in ~/.video-env with uv"
  command -v uv >/dev/null 2>&1 && uv venv -q "$HOME/.video-env" && VIRTUAL_ENV="$HOME/.video-env" uv pip install -q manim librosa soundfile \
    && echo "   ok: use ~/.video-env/bin/manim and ~/.video-env/bin/python" \
    || echo "   ! install Python 3.10+, ffmpeg, cairo and pango (Linux: libcairo2-dev libpango1.0-dev), then rerun"; }

echo "4/4 Blender MCP (needs Blender installed)..."
if command -v uvx >/dev/null 2>&1; then
  echo "   Run when Blender is installed:  uvx mcp-for-blender setup"
else
  echo "   Install uv first: curl -LsSf https://astral.sh/uv/install.sh | sh  then: uvx mcp-for-blender setup"
fi

for t in ffmpeg node git; do command -v $t >/dev/null 2>&1 || echo "   ! missing: $t"; done
echo "Done. Restart Claude Code, then try: \"make a 30-second reel explaining ... \""
echo "Lemo-Opuscar downloads its style library to ~/lemo-opuscar on first use."
echo "React Three Rapier is installed per project (npm i @react-three/rapier) when a video needs it."
