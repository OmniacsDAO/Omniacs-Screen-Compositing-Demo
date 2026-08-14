"""
Step 4-5: Composite the terminal footage into the detected monitor region
for every Lab_Shot_07 frame, then reassemble into a finished video.

Run with: conda activate sam3 && python D:\\ai_work\\sam3\\composite_and_build_video.py
"""

import os
import re
import subprocess
from PIL import Image

LABSHOT_FRAMES = r"C:\Users\BasecampKeith\Desktop\omniacs_coding_video_output\labshot07_frames"
TERMINAL_FRAMES = r"C:\Users\BasecampKeith\Desktop\omniacs_coding_video_output\terminal_frames"
BOXES_LOG = r"C:\Users\BasecampKeith\Desktop\omniacs_coding_video_output\monitor_boxes_log.txt"
COMPOSITE_FRAMES_OUT = r"C:\Users\BasecampKeith\Desktop\omniacs_coding_video_output\composite_frames"
FINAL_VIDEO_OUT = r"C:\Users\BasecampKeith\Desktop\omniacs_coding_video_output\FINAL_composite.mp4"

os.makedirs(COMPOSITE_FRAMES_OUT, exist_ok=True)

# --- Parse the boxes log into a dict: frame_index -> (x_min, y_min, x_max, y_max) ---
boxes_by_frame = {}
box_pattern = re.compile(
    r"Frame (\d+): box=\[\s*([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s*\]"
)
with open(BOXES_LOG) as f:
    for line in f:
        match = box_pattern.match(line.strip())
        if match:
            idx = int(match.group(1))
            box = tuple(float(match.group(i)) for i in range(2, 6))
            boxes_by_frame[idx] = box

print(f"Loaded {len(boxes_by_frame)} boxes from log.")

# --- Get sorted frame lists ---
labshot_files = sorted(os.listdir(LABSHOT_FRAMES))
terminal_files = sorted(os.listdir(TERMINAL_FRAMES))

num_labshot = len(labshot_files)
num_terminal = len(terminal_files)
print(f"Lab_Shot_07 frames: {num_labshot}, Terminal frames: {num_terminal}")

# --- Composite each frame ---
for i, labshot_filename in enumerate(labshot_files):
    if i not in boxes_by_frame:
        print(f"  Frame {i}: no box detected, using original frame unmodified.")
        base_img = Image.open(os.path.join(LABSHOT_FRAMES, labshot_filename)).convert("RGB")
        base_img.save(os.path.join(COMPOSITE_FRAMES_OUT, f"comp_{i:04d}.png"))
        continue

    x_min, y_min, x_max, y_max = boxes_by_frame[i]
    box_width = int(x_max - x_min)
    box_height = int(y_max - y_min)

    # Map this Lab_Shot_07 frame index to a terminal frame index
    # (loop the terminal footage if it's shorter, or sample if longer)
    terminal_idx = i % num_terminal
    terminal_filename = terminal_files[terminal_idx]

    base_img = Image.open(os.path.join(LABSHOT_FRAMES, labshot_filename)).convert("RGB")
    screen_img = Image.open(os.path.join(TERMINAL_FRAMES, terminal_filename)).convert("RGB")

    # Resize the terminal frame to fit the detected box exactly
    screen_resized = screen_img.resize((box_width, box_height))

    # Paste it into the base frame at the box position
    base_img.paste(screen_resized, (int(x_min), int(y_min)))
    base_img.save(os.path.join(COMPOSITE_FRAMES_OUT, f"comp_{i:04d}.png"))

    if (i + 1) % 20 == 0 or i == num_labshot - 1:
        print(f"  Composited {i+1}/{num_labshot} frames...")

print(f"\nAll frames composited to {COMPOSITE_FRAMES_OUT}")

# --- Reassemble into a video at 30fps ---
print("\nBuilding final video...")
cmd = [
    "ffmpeg", "-y",
    "-framerate", "30",
    "-i", os.path.join(COMPOSITE_FRAMES_OUT, "comp_%04d.png"),
    "-c:v", "libx264", "-pix_fmt", "yuv420p",
    FINAL_VIDEO_OUT
]
result = subprocess.run(cmd, capture_output=True, text=True)

if result.returncode != 0:
    print("FFmpeg error building final video:")
    print(result.stderr)
else:
    print(f"Done! Final video saved to: {FINAL_VIDEO_OUT}")