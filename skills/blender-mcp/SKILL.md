---
name: blender-mcp
description: Build and render 3D scenes and animations in Blender by driving it through the Blender MCP server (github.com/ahujasid/blender-mcp, now published as mcp-for-blender). Use when someone wants a 3D scene, product shot, logo reveal, character or environment, a camera fly-through, physics in Blender, or to render a Blender animation to video, or asks to set up Blender MCP.
---

# Blender MCP

The server lets Claude talk to a running Blender: inspect the scene, create and edit objects and materials, run
Blender Python, and take viewport screenshots. Blender itself must run on the person's computer.

## Setup (on the person's computer, once)

1. Blender 3.6+ installed and opened.
2. One command sets up the addon and Claude: `uvx mcp-for-blender setup`
   (no uv? macOS/Linux: `curl -LsSf https://www.mcp-for-blender.com/install.sh | sh`).
   Manual alternative for Claude Code: `claude mcp add blender uvx mcp-for-blender`, then install `addon.py`
   from the repo in Blender (Edit > Preferences > Add-ons > Install) and enable it.
3. Fully quit and reopen Claude. In Blender's sidebar (N) open the BlenderMCP tab; the server starts with Blender.
4. Check: the `blender` MCP tools are listed (`get_scene_info` answers).

If the tools aren't connected (a cloud session, or Blender closed), say so, and offer to write a standalone
Blender Python script instead that the person runs with `blender -b -P scene.py` to render without the MCP.

## Workflow

1. `get_scene_info` first; never assume what's in the scene.
2. Build in small steps with `execute_blender_code` (bpy). After each step take a viewport screenshot and look.
3. Animate with keyframes (`obj.keyframe_insert("location", frame=f)`); 30 fps, set `scene.frame_end`.
4. Render: EEVEE for speed, Cycles for quality. Vertical reels: `render.resolution_x=1080`, `resolution_y=1920`.
   Output to FFmpeg MPEG-4 / H.264, or PNG frames then `ffmpeg -framerate 30 -i f_%04d.png -pix_fmt yuv420p out.mp4`.
5. For music sync, read beat times from the `librosa-audio` skill and key frames on them (`frame = round(t*30)`).

## Care

Running code in Blender can change or delete the person's scene: save first (`bpy.ops.wm.save_as_mainfile`) or
work in a new file. Asset downloads (Poly Haven, Sketchfab, Hyper3D) are optional integrations toggled in the
addon panel; some need the person's own API key, which they enter there, never in chat.
