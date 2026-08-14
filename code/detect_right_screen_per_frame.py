"""
Step 1 (logo swap): Detect the RIGHT wall monitor (old OmniAnalytics logo
screen) across every frame, reusing the same proven per-frame approach.

Run with: conda activate sam3 && python D:\\ai_work\\sam3\\detect_right_screen_per_frame.py
"""

import os
import torch
import numpy as np
from PIL import Image
import sam3
from sam3 import build_sam3_image_model
from sam3.model.sam3_image_processor import Sam3Processor

torch.backends.cuda.matmul.allow_tf32 = True
torch.backends.cudnn.allow_tf32 = True
torch.autocast("cuda", dtype=torch.bfloat16).__enter__()
torch.inference_mode().__enter__()

sam3_root = os.path.join(os.path.dirname(sam3.__file__), "..")
bpe_path = f"{sam3_root}/assets/bpe_simple_vocab_16e6.txt.gz"

FRAMES_FOLDER = r"C:\Users\BasecampKeith\Desktop\omniacs_coding_video_output\labshot07_frames"
BOXES_OUT_LOG = r"C:\Users\BasecampKeith\Desktop\omniacs_coding_video_output\right_screen_boxes_log.txt"

DETECT_PROMPT = "wall mounted screen"
RIGHT_SIDE_MIN_X_FRACTION = 0.6  # only accept detections in the right 40% of frame width

print("Loading SAM 3 image model...")
model = build_sam3_image_model(bpe_path=bpe_path)
processor = Sam3Processor(model, confidence_threshold=0.25)
print("Model loaded!")

frame_files = sorted([f for f in os.listdir(FRAMES_FOLDER) if f.endswith(".png")])
total = len(frame_files)
print(f"Found {total} frames to process.\n")

log_lines = []
lost_frames = []

for i, filename in enumerate(frame_files):
    frame_path = os.path.join(FRAMES_FOLDER, filename)
    image = Image.open(frame_path).convert("RGB")
    frame_width, frame_height = image.size

    inference_state = processor.set_image(image)
    results = processor.set_text_prompt(prompt=DETECT_PROMPT, state=inference_state)

    num_detections = results["boxes"].shape[0]
    best_box = None
    best_score = -1
    for j in range(num_detections):
        box = results["boxes"][j].cpu().numpy()
        score = results["scores"][j].item()
        x_min = box[0]
        if x_min > frame_width * RIGHT_SIDE_MIN_X_FRACTION and score > best_score:
            best_box = box
            best_score = score

    if best_box is None:
        lost_frames.append(i)
        log_lines.append(f"Frame {i}: NOT DETECTED")
        continue

    log_lines.append(f"Frame {i}: box={best_box}, score={best_score:.2f}")

    if (i + 1) % 20 == 0 or i == total - 1:
        print(f"  Processed {i+1}/{total} frames...")

with open(BOXES_OUT_LOG, "w") as f:
    f.write("\n".join(log_lines))

print(f"\nDone. {total - len(lost_frames)}/{total} frames detected successfully.")
if lost_frames:
    print(f"NOT detected on {len(lost_frames)} frame(s): {lost_frames[:20]}{'...' if len(lost_frames) > 20 else ''}")
print(f"Log saved to {BOXES_OUT_LOG}")