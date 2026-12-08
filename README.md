<p align="center">
  <img src="./assets/hero.svg" alt="Abdulbosit. I build tools that notice what changed, and leave the decision to a person. A before and after swipe over a satellite scene reveals a new construction site tagged requires_review." width="100%" />
</p>

I'm Abdulbosit, from Uzbekistan. I make software that watches for change, shows a person exactly where it happened, and lets them decide what to do about it. So far that has meant satellite imagery and tools for working with AI coding agents. Away from the screen it means a CNC machine and 3D printers.

<br />

## What I'm building

<p align="center">
  <a href="https://github.com/Abdulbosit1215/cosmonova-construction-review">
    <img src="./assets/card-review-queue.svg" alt="Construction change review queue. 1,985 flagged sites in three tiers: A 597, B 577, C 811. 14 of the top 20 were construction; 0 false positives and 3 missed in a 26-point check." width="100%" />
  </a>
</p>

This is our entry for Uzspace Challenge 2, built with team COSMONOVA. It compares two years of Sentinel-2 imagery over the eastern edge of Tashkent and hands planners a ranked list instead of a map full of polygons. The detection models are pretrained, not trained by us. We tuned the thresholds on 8 development points and report results on 26 others.

[Read the code](https://github.com/Abdulbosit1215/cosmonova-construction-review) or [its earlier repository](https://github.com/Abdulbosit1215/UZSPACE-ILLEGAL_CONSTRUCTIONS).

<br />

<p align="center">
  <a href="https://github.com/Abdulbosit1215/VibeStudio">
    <img src="./assets/card-vibestudio.svg" alt="VibeStudio. Draw a red box on a page and press Show my agent. The agent receives a screenshot, the CSS selector and the computed styles." width="100%" />
  </a>
</p>

Telling an AI agent "the button, no, the other one, a bit lower" wastes everyone's time. VibeStudio lets you point at it instead. It also edits live sites visually and cuts video on a multi-track timeline, and it runs locally next to whichever agent you already use.

[Read the code](https://github.com/Abdulbosit1215/VibeStudio)

<br />

## Rules I keep

**A model flags, a person decides.**
Every site in the review queue stays `requires_review`. Triage lives in its own column, and nothing the model says can change it.

**Tune on one set, report on another.**
The 8 development points set the thresholds. The 26 validation points are only ever reported, never used to adjust anything.

**Write down where each number comes from.**
Every constant in the README has a source. When a weight is hand-set, it says hand-set.

**Say who labelled it.**
The audit labels come from an AI model reading 10 m imagery, not from surveyors. The README says that next to the result, not in a footnote.

<br />

## On the bench

Things I've forked to read and learn from, because the best way into a field is a working system:

| Repository | What it is |
| :-- | :-- |
| [PANO-3U-QBST](https://github.com/Abdulbosit1215/PANO-3U-QBST) | An open-source 3U CubeSat: drawings, STEP files, KiCad boards and docs |
| [fprime-](https://github.com/Abdulbosit1215/fprime-) | F Prime, a flight software and embedded systems framework |
| [linobot2](https://github.com/Abdulbosit1215/linobot2) | Autonomous mobile robots with 2WD, 4WD and Mecanum drive |
| [main-gate-alpr](https://github.com/Abdulbosit1215/main-gate-alpr) | Licence plate recognition with fine-tuned YOLOv8, OCR and a Hikvision camera |
| [ultralytics](https://github.com/Abdulbosit1215/ultralytics) | YOLO detection, segmentation, pose estimation and tracking |

<br />

## Tools I use

| | |
| :-- | :-- |
| **Imagery and models** | Sentinel-2, PyTorch, GeoPackage and GeoJSON, DuckDB |
| **Web** | TypeScript, React, Vite, Tailwind, Leaflet, FastAPI |
| **Agents** | MCP, Claude Code, Codex, Cursor |
| **Shipping** | Docker, FFmpeg, PowerShell |
| **Hardware** | ESP32, KiCad, Fusion 360 |

<br />

## Say hello

I'm on X as [@Abdulbosit1215](https://x.com/Abdulbosit1215), and the rest of my work is in [my repositories](https://github.com/Abdulbosit1215?tab=repositories). If you work with satellite data, agent tooling or small machines, open an issue on any of the projects above.

<sub>The three graphics are hand-built SVGs with the text converted to outlines. The terrain in the header is made up; the numbers in the cards are from our own validation files.</sub>
