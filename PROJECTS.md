# Engineering notes and projects

[Back to the profile](https://github.com/Abdulbosit1215) · [Interactive portfolio](https://abdulbosit1215.github.io/) · [Build journal](https://abdulbosit1215.github.io/#journal) · [Try a feedback pin](https://abdulbosit1215.github.io/#try-pin)

## Tools you can use

[Compare two images](https://abdulbosit1215.github.io/#compare) on your own device, pin a change and download the annotated PNG. [Check a print](https://abdulbosit1215.github.io/#spool) with a scale reading, empty reel weight and adjustable reserve. [Download the sample data](https://abdulbosit1215.github.io/#downloads) or [open all tools](https://abdulbosit1215.github.io/#tools).

## [VibeStudio](https://github.com/Abdulbosit1215/VibeStudio)

I built VibeStudio so I can point to a button or video frame and show my coding agent what to fix. When I pin a button, the agent gets a screenshot, CSS selector and styles over MCP.

<a href="https://cdn.jsdelivr.net/gh/Abdulbosit1215/VibeStudio@a2a7388262b209b8386deb4eecfa02d9e8786b2a/.github/assets/vibestudio-demo.mp4">
  <picture>
    <source media="(max-width: 600px)" srcset="./assets/feedback-compact.svg">
    <img src="./assets/feedback.svg" width="100%" alt="Illustration of a VibeStudio pin changing a blue Launch button to amber. Watch the 68-second demo.">
  </picture>
</a>

[Watch 68s demo](https://cdn.jsdelivr.net/gh/Abdulbosit1215/VibeStudio@a2a7388262b209b8386deb4eecfa02d9e8786b2a/.github/assets/vibestudio-demo.mp4) · [Install](https://github.com/Abdulbosit1215/VibeStudio#install) · [Latest release](https://github.com/Abdulbosit1215/VibeStudio/releases/latest)

<details>
<summary>See the editor and try it locally</summary>

[![VibeStudio with a red feedback pin on the Start free button, ready to send to an agent.](https://raw.githubusercontent.com/Abdulbosit1215/VibeStudio/98edbbb4b704bdd9a9b27e0d0b2eeced20724d84/.github/assets/screenshots/show-my-agent.png)](https://github.com/Abdulbosit1215/VibeStudio#show-my-agent)

With Node.js 18 or later, run these commands in a website or video project. The setup step backs up and updates the configuration of every detected agent. You can skip that step and [connect an agent by hand](https://github.com/Abdulbosit1215/VibeStudio#install).

```sh
npm install --global vibestudio-mcp
vibestudio setup --all-detected
vibestudio open .
```

[Explore the MCP tools](https://github.com/Abdulbosit1215/VibeStudio#mcp-tools) · [Ask a question](https://github.com/Abdulbosit1215/VibeStudio/discussions)

</details>

<details>
<summary>Engineering note · Why did a phone screenshot come with desktop CSS?</summary>

When you switched from desktop to phone, the same heading could shrink from **112 px to 62.4 px**. VibeStudio kept the measurements from when you first selected it, so an agent could get a phone screenshot with the old desktop font size.

In [v0.5.6](https://github.com/Abdulbosit1215/VibeStudio/releases/tag/v0.5.6), the editor reads the styles again on resize and just before capture. The [regression test](https://github.com/Abdulbosit1215/VibeStudio/blob/v0.5.6/tests/bridge-styles.mjs) changes the font a second time to check that the agent gets the latest value.

</details>

## [COSMONOVA](https://github.com/Abdulbosit1215/cosmonova-construction-review)

I led our team in Uzspace Challenge 2. We compared Sentinel-2 images from 2023 and 2025 across **527 km²** of New Tashkent and ranked **1,985 sites** for planners to review.

[Explore all 1,985 sites](https://frontend-amber-beta-80.vercel.app/) · [Review queue (CSV)](https://raw.githubusercontent.com/Abdulbosit1215/cosmonova-construction-review/main/outputs/review_queue.csv)

The map shows a saved analysis. Filter by priority or drag the divider at one of four sites with before-and-after imagery.

**Which image shows the stadium?** Which red outline covers the most ground?

![Three Sentinel-2 views of New Tashkent. A has a cluster of dark roofs, B has a white oval around a green field and C has a group of new buildings.](./assets/spot-the-stadium.svg)

<sub>Contains modified Copernicus Sentinel data (August 2025). Red outlines mark detected changes.</sub>

<details>
<summary>See the answers and compare both years</summary>

**B** is the stadium. The white oval surrounds the pitch. **A** has the largest detected change at **4.57 hectares**, followed by C at 4.17 and B at 2.17.

[![Four views of New Tashkent changing between August 2023 and August 2025. Open the stadium comparison on the map.](./assets/site-swipes.svg)](https://frontend-amber-beta-80.vercel.app/#CHG-0012)

Compare the satellite images yourself for [A · Sports complex](https://frontend-amber-beta-80.vercel.app/#CHG-0009), [B · Stadium](https://frontend-amber-beta-80.vercel.app/#CHG-0012) or [C · City block](https://frontend-amber-beta-80.vercel.app/#CHG-0003).

</details>

<details>
<summary>How well did the ranking work?</summary>

An AI review of the cadastre-aware v3 queue’s [top 20 sites](https://github.com/Abdulbosit1215/cosmonova-construction-review/blob/main/audit/precision_at_k_cadastre.json) identified 14 as construction, ruled out one and left five uncertain. The [earlier spring ranking](https://github.com/Abdulbosit1215/cosmonova-construction-review/blob/main/audit/precision_at_k_spring.json) put 15 construction sites in its top 20. These are two different rankings. In a [separate check](https://github.com/Abdulbosit1215/cosmonova-construction-review/blob/main/outputs/summary_metrics.csv), the pipeline caught 7 of 10 known changes and correctly left all 10 unchanged points unflagged. Six more points were uncertain. These small samples tell us where to investigate further.

[![Review queue by priority, with 597 sites in tier A, 577 in B and 811 in C.](./assets/card-review-queue.svg)](https://github.com/Abdulbosit1215/cosmonova-construction-review#results)

[Results and methodology](https://github.com/Abdulbosit1215/cosmonova-construction-review#results) · [Limitations](https://github.com/Abdulbosit1215/cosmonova-construction-review#limitations)

</details>

## [Hybrid SVG Video](https://github.com/Abdulbosit1215/Hybrid-SVG-VIDEO)

I use RIFE to smooth SVG motion and render the text separately at **60 fps** so moving letters stay sharp.

<a href="https://github.com/Abdulbosit1215/Hybrid-SVG-VIDEO/blob/main/assets/hero_comparison.gif">
  <picture>
    <source media="(max-width: 600px)" srcset="./assets/layers-compact.svg">
    <img src="./assets/layers.svg" width="100%" alt="An illustrated mountain scene and the title ORBIT combine in the last frame. Open the actual render comparison.">
  </picture>
</a>

[Inspect a frame](https://abdulbosit1215.github.io/#inspect-type) · [Compare the renders](https://github.com/Abdulbosit1215/Hybrid-SVG-VIDEO/blob/main/assets/hero_comparison.gif) · [Explore the scene](https://github.com/Abdulbosit1215/Hybrid-SVG-VIDEO/tree/main/examples/demo_scene)

<details>
<summary>Which renderer was faster?</summary>

On a GTX 1650, rendering a three-second 1080p clip took **28.64 seconds** at native 60 fps and **37.66 seconds** with RIFE interpolation. For this scene, the cost of interpolation outweighed the time saved by drawing fewer frames.

[Read the benchmark](https://github.com/Abdulbosit1215/Hybrid-SVG-VIDEO#benchmarks) · [Render your first clip](https://github.com/Abdulbosit1215/Hybrid-SVG-VIDEO#quick-start)

</details>

## On my workbench

My team and I built a carbon-fibre car shell for the Shell Eco-marathon. I’m now working on a CNC machine called **MyCNC** and two tools for 3D printing, **PRINTCHI** and **Smart Spool**.

[Simulated orbit](https://abdulbosit1215.github.io/#orbit) · [Workshop illustrations](https://abdulbosit1215.github.io/#workshop) · [ESP32-S references](https://github.com/Abdulbosit1215/ESP32-s) · [3D CubeSat concept](./assets/cubesat.stl)

<details>
<summary>Three smaller projects you can explore</summary>

- [ScreenShot](https://github.com/Abdulbosit1215/ScreenShot) captured [my entire portfolio in one PNG](https://github.com/Abdulbosit1215/ScreenShot/blob/main/docs/portfolio.png) using Playwright and Chromium.
- [Simple Delivery Bot](https://github.com/Abdulbosit1215/Simple-Delivery-Bot#try-the-menu) lets you browse a Telegram menu in Uzbek, Russian or English.
- [Wiki Bot](https://github.com/Abdulbosit1215/Wiki_bot) gives you a short Wikipedia summary in Telegram. Try the Uzbek edition with `Toshkent`.

</details>

<details>
<summary>My flight plan, tools and references</summary>

![My path from early GitHub projects and computer vision to a carbon-fibre car, VibeStudio and COSMONOVA. Long-term goals include a hardware company and a CubeSat.](./assets/flight-plan.svg)

- **Software** · Python, TypeScript, React, FastAPI, PyTorch, YOLO, Leaflet and FFmpeg
- **Hardware** · ESP32, KiCad, Fusion 360, CNC and carbon fibre
- **Projects I study** · [PANO 3U CubeSat](https://github.com/Abdulbosit1215/PANO-3U-QBST), [JPL’s F Prime](https://github.com/Abdulbosit1215/fprime-), [Linorobot2](https://github.com/Abdulbosit1215/linobot2) and [Ultralytics](https://github.com/Abdulbosit1215/ultralytics)

[See my projects and goals on the radar](./assets/hero.svg)

</details>

<details>
<summary>Inside the 3U CubeSat concept</summary>

[![Concept for a CubeSat with two folding solar arrays and a camera pointing at Earth.](./assets/cubesat.svg)](./assets/cubesat.stl)

[Rotate the 3D model](./assets/cubesat.stl)

```mermaid
flowchart TB
    EPS["Solar panels and power supply"] --> OBC["Flight computer · F Prime"]
    OBC <--> ADCS["Attitude control"]
    OBC <--> CAM["Earth observation camera"]
    OBC <--> COM["Radio link to Tashkent"]
```

</details>

<details>
<summary>How I built this README</summary>

Python draws the [skyline](./scripts/skyline.py) and the [launch sequence](./scripts/launch.py) as animated SVGs. Each stage opens with GitHub’s built-in expandable sections.

[Sunset skyline](./assets/tashkent.svg) · [Night skyline](./assets/tashkent-night.svg) · [README template](./scripts/README.template.md) · [Build script](./scripts/build.py)

</details>

<details>
<summary>Project activity, package releases and npm downloads</summary>

[![Commits to my three featured projects, latest package versions and weekly npm downloads. Open the report for counts and dates.](./activity/week.svg)](./activity/README.md)

[Data and sources](./activity/README.md) · [Languages](https://github-profile-summary-cards.vercel.app/api/cards/most-commit-language?username=Abdulbosit1215&theme=github_dark) · [Commits by hour](https://github-profile-summary-cards.vercel.app/api/cards/productive-time?username=Abdulbosit1215&theme=github_dark&utcOffset=5)

</details>
