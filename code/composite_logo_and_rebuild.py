"""
Step 4-5 (logo swap): Composite the OmniacsDAO logo into the right screen
region, building on top of the ALREADY-composited frames (which have the
terminal footage on the left screen), then reassemble into the final video.

Plays the logo animation through once, then holds on its final frame for
any remaining frames (natural for a logo reveal, avoids an awkward loop-jump).

Run with: conda activate sam3 && python D:\\ai_work\\sam3\\composite_logo_and_rebuild.py
"""

import os
import re
import subprocess
from PIL import Image

# Source: the frames that ALREADY have the terminal footage composited in
EXISTING_COMPOSITE_FRAMES = r"C:\Users\BasecampKeith\Desktop\omniacs_coding_video_output\composite_frames"
LOGO_FRAMES = r"C:\Users\BasecampKeith\Desktop\omniacs_coding_video_output\logo_frames"
RIGHT_BOXES_LOG = r"C:\Users\BasecampKeith\Desktop\omniacs_coding_video_output\right_screen_boxes_log.txt"
FINAL_COMPOSITE_FRAMES_OUT = r"C:\Users\BasecampKeith\Desktop\omniacs_coding_video_output\composite_frames_v2"
FINAL_VIDEO_OUT = r"C:\Users\BasecampKeith\Desktop\omniacs_coding_video_output\FINAL_composite_v2.mp4"

os.makedirs(FINAL_COMPOSITE_FRAMES_OUT, exist_ok=True)

# --- Parse the right-screen boxes log ---
boxes_by_frame = {}
box_pattern = re.compile(
    r"Frame (\d+): box=\[\s*([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s*\]"
)
with open(RIGHT_BOXES_LOG) as f:
    for line in f:
        match = box_pattern.match(line.strip())
        if match:
            idx = int(match.group(1))
            box = tuple(float(match.group(i)) for i in range(2, 6))
            boxes_by_frame[idx] = box

print(f"Loaded {len(boxes_by_frame)} right-screen boxes from log.")

existing_files = sorted(os.listdir(EXISTING_COMPOSITE_FRAMES))
logo_files = sorted(os.listdir(LOGO_FRAMES))

num_existing = len(existing_files)
num_logo = len(logo_files)
print(f"Existing composite frames: {num_existing}, Logo frames: {num_logo}")

for i, existing_filename in enumerate(existing_files):
    base_img = Image.open(os.path.join(EXISTING_COMPOSITE_FRAMES, existing_filename)).convert("RGB")

    if i not in boxes_by_frame:
        print(f"  Frame {i}: no right-screen box detected, leaving unchanged.")
        base_img.save(os.path.join(FINAL_COMPOSITE_FRAMES_OUT, f"comp_{i:04d}.png"))
        continue

    x_min, y_min, x_max, y_max = boxes_by_frame[i]
    box_width = int(x_max - x_min)
    box_height = int(y_max - y_min)

    # Play logo animation once, then hold on its last frame
    logo_idx = min(i, num_logo - 1)
    logo_filename = logo_files[logo_idx]
    logo_img = Image.open(os.path.join(LOGO_FRAMES, logo_filename)).convert("RGB")

    logo_resized = logo_img.resize((box_width, box_height))
    base_img.paste(logo_resized, (int(x_min), int(y_min)))
    base_img.save(os.path.join(FINAL_COMPOSITE_FRAMES_OUT, f"comp_{i:04d}.png"))

    if (i + 1) % 20 == 0 or i == num_existing - 1:
        print(f"  Composited {i+1}/{num_existing} frames...")

print(f"\nAll frames composited to {FINAL_COMPOSITE_FRAMES_OUT}")

# --- Reassemble into the final video ---
print("\nBuilding final video...")
cmd = [
    "ffmpeg", "-y",
    "-framerate", "30",
    "-i", os.path.join(FINAL_COMPOSITE_FRAMES_OUT, "comp_%04d.png"),
    "-c:v", "libx264", "-pix_fmt", "yuv420p",
    FINAL_VIDEO_OUT
]
result = subprocess.run(cmd, capture_output=True, text=True)

if result.returncode != 0:
    print("FFmpeg error building final video:")
    print(result.stderr)
else:
    print(f"Done! Final video saved to: {FINAL_VIDEO_OUT}")