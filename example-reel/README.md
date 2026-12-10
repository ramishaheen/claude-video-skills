# Example: the reel "كيف كلود بعمل فيديوهات"
Made entirely in code with two of these skills.
1. `python music.py`              -> music.wav (original 120 BPM beat, no licensing issues)
2. `python beats.py music.wav`    -> audio.json (librosa: beats + loudness per frame)
3. `manim -qh -r 1080,1920 --fps 30 reel.py Reel` (every cut snaps to librosa's beats; ends on a QR code card, needs `pip install qrcode`); cover: `manim -s -qh -r 1080,1920 reel.py Cover`
4. `ffmpeg -i media/videos/reel/1920p30/Reel.mp4 -i music.wav -map 0:v -map 1:a -c:v libx264 -pix_fmt yuv420p -c:a aac -shortest final.mp4`
Needs the Noto Sans Arabic and Noto Kufi Arabic fonts.
