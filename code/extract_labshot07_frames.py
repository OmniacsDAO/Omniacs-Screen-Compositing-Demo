"""
Step 1: Extract every frame from Lab_Shot_07.mp4 into a folder,
so SAM 3's video tracker can process them.

Run with: conda activate sam3 && python D:\\ai_work\\sam3\\extract_labshot07_frames.py
"""

import os
import subprocess

SOURCE_VIDEO = r"C:\Users\BasecampKeith\Desktop\omniacs_coding_video_sources\Lab_Shot_07.mp4"
FRAMES_OUT = r"C:\Users\BasecampKeith\Desktop\omniacs_coding_video_output\labshot07_frames"

os.makedirs(FRAMES_OUT, exist_ok=True)

# Extract frames as sequential PNGs: frame_0001.png, frame_0002.png, etc.
cmd = [
    "ffmpeg", "-y", "-i", SOURCE_VIDEO,
    os.path.join(FRAMES_OUT, "frame_%04d.png")
]

print("Extracting frames from Lab_Shot_07.mp4...")
result = subprocess.run(cmd, capture_output=True, text=True)

if result.returncode != 0:
    print("FFmpeg error:")
    print(result.stderr)
else:
    frame_count = len([f for f in os.listdir(FRAMES_OUT) if f.endswith(".png")])
    print(f"Done. Extracted {frame_count} frames to {FRAMES_OUT}")