"""
Step 3 (logo swap): Extract frames from the OmniacsDAO logo video.

Run with: conda activate sam3 && python D:\\ai_work\\sam3\\extract_logo_frames.py
"""

import os
import subprocess

SOURCE_VIDEO = r"C:\Users\BasecampKeith\Desktop\omniacs_coding_video_sources\omniacs_dao_logo_noaudio.mp4"
FRAMES_OUT = r"C:\Users\BasecampKeith\Desktop\omniacs_coding_video_output\logo_frames"

os.makedirs(FRAMES_OUT, exist_ok=True)

cmd = [
    "ffmpeg", "-y", "-i", SOURCE_VIDEO,
    os.path.join(FRAMES_OUT, "frame_%04d.png")
]

print("Extracting frames from omniacs_dao_logo_noaudio.mp4...")
result = subprocess.run(cmd, capture_output=True, text=True)

if result.returncode != 0:
    print("FFmpeg error:")
    print(result.stderr)
else:
    frame_count = len([f for f in os.listdir(FRAMES_OUT) if f.endswith(".png")])
    print(f"Done. Extracted {frame_count} frames to {FRAMES_OUT}")