# \# Compositing Real Content into the Omniacs: Screen Replacement with SAM 3

# 

# !\[status](https://img.shields.io/badge/status-complete-brightgreen)

# 

# During August of 2026, one of our Omniacs in Training explored how SAM 3 (Meta's segmentation model) could be used to composite real footage directly into an animated Omniacs scene — replacing what was on-screen for two characters with content that actually reflects the work happening behind the scenes. This repository documents that process.

# 

# This repo houses the finished video, the detection logs, and every script used to produce it — from a rendered Lab\_Shot scene showing two Omniacs at work in a lab.

# 

# \## Video

# 

# \*\*Title:\*\* Omniacs at Work — Screen Compositing Demo

# \*\*Organization:\*\* Omniacs DAO

# \*\*Source scene:\*\* Lab\_Shot\_07

# \*\*Runtime:\*\* \~6.3 seconds

# \*\*Main theme:\*\* Real work, shown on real screens.

# 

# \## Overview

# 

# This project takes a rendered animation of two Omniacs characters in a lab setting and replaces the content on two of the room's screens:

# 

# \- \*\*The left wall monitor\*\* — originally a placeholder dashboard graphic — now shows real terminal output from the Omniacs' own SAM 3 Agent demo, so it looks like the characters are genuinely running code.

# \- \*\*The right wall monitor\*\* — originally displaying an old OmniAnalytics group logo — now shows the current OmniacsDAO logo reveal animation.

# 

# Both replacements were done frame-by-frame, tracking each screen's exact position and perspective across the whole clip so the composited content sits naturally in the scene rather than looking pasted on.

# 

# \## How It Works

# 

# \### 1. Detecting the screens

# 

# Since the source scene has camera movement, each screen's position shifts slightly frame to frame. SAM 3's image detector was run independently on every extracted frame, using a text prompt (`"wall mounted screen"`) to locate the correct monitor each time — filtering by which side of the frame it appeared on to distinguish the left and right screens from each other.

# 

# \### 2. Preparing the replacement footage

# 

# \- The left screen's replacement (real terminal output) was recorded, trimmed, and had its resolution matched to the scene.

# \- The right screen's replacement (the OmniacsDAO logo) had its audio stripped, since only the visual reveal animation was needed.

# 

# \### 3. Compositing

# 

# For every frame, the corresponding replacement footage frame was resized to exactly fit that frame's detected screen position, then pasted directly into the scene. The logo animation plays through once and then holds on its final frame for the remainder of the clip, since a logo reveal naturally settles rather than loops.

# 

# \### 4. Reassembly

# 

# All composited frames were stitched back into a finished video at the scene's original 30fps, producing the final result.

# 

# \## Repository Contents

# 

# ```

# .

# ├── README.md

# ├── output/

# │   ├── FINAL\_composite\_v2.mp4

# │   ├── monitor\_boxes\_log.txt

# │   └── right\_screen\_boxes\_log.txt

# └── code/

# &#x20;   ├── extract\_labshot07\_frames.py

# &#x20;   ├── detect\_monitor\_per\_frame.py

# &#x20;   ├── detect\_right\_screen\_per\_frame.py

# &#x20;   ├── extract\_terminal\_frames.py

# &#x20;   ├── extract\_logo\_frames.py

# &#x20;   ├── composite\_and\_build\_video.py

# &#x20;   └── composite\_logo\_and\_rebuild.py

# ```

# 

# | Folder    | Purpose                                                                   |

# | --------- | -------------------------------------------------------------------------- |

# | `output/` | The finished video, plus per-frame detection logs for both screens         |

# | `code/`   | Every script used, in the order they were run to produce the final video   |

# 

# \## Suggested Uses for This Repository

# 

# \- A reference for future screen-replacement or compositing work using SAM 3

# \- A starting point for automating "real content on a rendered screen" effects

# \- A source of working detection + compositing code for similar Omniacs video projects

# 

# \## About Omniacs DAO

# 

# Omniacs DAO is a builder collective exploring AI, Web3, public goods, x402 payment infrastructure, data science, and community-owned experimentation.

# 

# The work in this repository reflects Omniacs DAO's broader goal: using AI tools to increase the speed and creativity with which a small team can produce real, polished content.

# 

# \## License

# 

# \- \*\*MIT License\*\*

# 

# \## Contact

# 

# For collaborations, workshops, or consulting inquiries, reach out through Omniacs DAO's official channels.

# 

# \- Website: <https://omniacsdao.xyz/>

# \- x402 experiments: <https://0000402.xyz/>

# \- GitHub: <https://github.com/OmniacsDAO>

# \- X / Twitter: <https://x.com/OmniacsDAO>

# 

# \## Support

# 

# If you like our AI related training and experiments, consider supporting the work with $IACS.

# $IACS (Base): 0x46e69Fa9059C3D5F8933CA5E993158568DC80EBf

