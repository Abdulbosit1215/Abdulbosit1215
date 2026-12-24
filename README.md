<!-- Edit scripts/README.template.md and run scripts/build.py to regenerate this file. -->

<p align="center">
  <a href="#launch-a-cubesat"><img src="./assets/tashkent.svg?v=d1422cfc" width="100%" alt="Abdulbosit · Tashkent, Uzbekistan. A satellite passes over the city at dusk. Jump to the CubeSat launch game." /></a>
</p>

**Salom!** I’m Abdulbosit. I use satellite images to map changes in New Tashkent. One day I want to launch a CubeSat from Uzbekistan.

[VibeStudio demo](https://cdn.jsdelivr.net/gh/Abdulbosit1215/VibeStudio@a2a7388262b209b8386deb4eecfa02d9e8786b2a/.github/assets/vibestudio-demo.mp4) · [Tashkent map](./assets/src/top-sites.geojson) · [Launch game](#launch-a-cubesat)

## Three projects to explore

### [VibeStudio](https://github.com/Abdulbosit1215/VibeStudio)

I built VibeStudio so I could point at a button on a live page and tell my coding agent “make this one amber.” It sends the agent a screenshot, the CSS selector and the current styles over MCP.

[Install VibeStudio](https://github.com/Abdulbosit1215/VibeStudio#install) · [Latest release](https://github.com/Abdulbosit1215/VibeStudio/releases/latest)

[![Illustrated example of a VibeStudio pin changing a blue Launch button to amber. Watch the 68-second demo.](./assets/feedback.svg?v=644a3f25)](https://cdn.jsdelivr.net/gh/Abdulbosit1215/VibeStudio@a2a7388262b209b8386deb4eecfa02d9e8786b2a/.github/assets/vibestudio-demo.mp4)

<details>
<summary>See the editor and try it locally</summary>

[![VibeStudio with a red feedback pin on the Start free button, ready to send to an agent.](https://raw.githubusercontent.com/Abdulbosit1215/VibeStudio/98edbbb4b704bdd9a9b27e0d0b2eeced20724d84/.github/assets/screenshots/show-my-agent.png)](https://github.com/Abdulbosit1215/VibeStudio#show-my-agent)

With Node.js 18 or later, run these commands inside a website or video project.

```sh
npm install --global vibestudio-mcp
vibestudio open .
```

[Connect your agent](https://github.com/Abdulbosit1215/VibeStudio#install) · [Explore the MCP tools](https://github.com/Abdulbosit1215/VibeStudio#mcp-tools) · [Ask a question](https://github.com/Abdulbosit1215/VibeStudio/discussions)

</details>

### [COSMONOVA](https://github.com/Abdulbosit1215/cosmonova-construction-review)

I led our team in Uzspace Challenge 2. We compared Sentinel-2 images from 2023 and 2025 across **527 km²** of New Tashkent and ranked **1,985 sites** for planners to review.

[Find the stadium on the map](./assets/src/top-sites.geojson) · [View the ranked sites (CSV)](https://github.com/Abdulbosit1215/cosmonova-construction-review/blob/main/outputs/review_queue.csv)

[![Four views of New Tashkent changing between August 2023 and August 2025. A stadium appears in the first image. Open the map of 12 sites.](./assets/site-swipes.svg?v=63c75abf)](./assets/src/top-sites.geojson)

<details>
<summary>How well did the ranking work?</summary>

An AI review of the [top 20 sites](https://github.com/Abdulbosit1215/cosmonova-construction-review/blob/main/audit/precision_at_k_cadastre.json) identified 14 as construction, ruled out one and left five uncertain. In a [separate check](https://github.com/Abdulbosit1215/cosmonova-construction-review/blob/main/outputs/summary_metrics.csv), the pipeline caught 7 of 10 known changes and correctly left all 10 unchanged points unflagged. Six more points were uncertain. These small samples tell us where to investigate further.

[![Review queue by priority, with 597 sites in tier A, 577 in B and 811 in C.](./assets/card-review-queue.svg?v=eedfda0e)](https://github.com/Abdulbosit1215/cosmonova-construction-review#results)

[Results and methodology](https://github.com/Abdulbosit1215/cosmonova-construction-review#results) · [Limitations](https://github.com/Abdulbosit1215/cosmonova-construction-review#limitations)

</details>

### [Hybrid SVG Video](https://github.com/Abdulbosit1215/Hybrid-SVG-VIDEO)

Smoothing an animation can warp the letters along with the background. I split the render into two layers so RIFE smooths the SVG motion while the text renders separately at **60 fps**.

[Watch the side-by-side comparison](https://github.com/Abdulbosit1215/Hybrid-SVG-VIDEO/blob/main/assets/hero_comparison.gif) · [Explore the demo scene](https://github.com/Abdulbosit1215/Hybrid-SVG-VIDEO/tree/main/examples/demo_scene)

<details>
<summary>Which renderer was faster?</summary>

On a GTX 1650, rendering a three-second 1080p clip took **28.64 seconds** at native 60 fps and **37.66 seconds** with RIFE interpolation. For this scene, the cost of interpolation outweighed the time saved by drawing fewer frames.

[Read the benchmark](https://github.com/Abdulbosit1215/Hybrid-SVG-VIDEO#benchmarks) · [Render your first clip](https://github.com/Abdulbosit1215/Hybrid-SVG-VIDEO#quick-start)

</details>

## What I build in the workshop

My team and I built a carbon-fibre car shell for the Shell Eco-marathon. I’m now working on a CNC machine called **MyCNC** and two tools for 3D printing, **PRINTCHI** and **Smart Spool**.

[ESP32-S hardware references](https://github.com/Abdulbosit1215/ESP32-s) · [Rotate my CubeSat concept](./assets/cubesat.stl)

<details>
<summary>My flight plan, tools and references</summary>

![My path from early GitHub projects and computer vision to a carbon-fibre car, VibeStudio and COSMONOVA. Long-term goals include a hardware company and a CubeSat.](./assets/flight-plan.svg?v=b57cf729)

- **Software** · Python, TypeScript, React, FastAPI, PyTorch, YOLO, Leaflet and FFmpeg
- **Hardware** · ESP32, KiCad, Fusion 360, CNC and carbon fibre
- **Projects I study** · [PANO 3U CubeSat](https://github.com/Abdulbosit1215/PANO-3U-QBST), [JPL’s F Prime](https://github.com/Abdulbosit1215/fprime-), [Linorobot2](https://github.com/Abdulbosit1215/linobot2) and [Ultralytics](https://github.com/Abdulbosit1215/ultralytics)

[See my projects and goals on the radar](./assets/hero.svg?v=7fc74121)

</details>

## Launch a CubeSat

Open each stage of this simulated flight, then choose a site to photograph. The images come from Sentinel-2.

![Four stages from liftoff to the first image of New Tashkent.](./assets/launch-console.svg?v=543c447d)

<details>
<summary><b>1 · Ignite the engines</b></summary>

![Liftoff from the simulated launch pad in Uzbekistan.](./assets/launch-1.svg?v=b1e465f3)

<details>
<summary><b>2 · Separate the booster</b> at 68 km</summary>

![The booster falls away as the upper stage climbs.](./assets/launch-2.svg?v=5ad631fe)

<details>
<summary><b>3 · Deploy the CubeSat</b> at 520 km</summary>

![The CubeSat unfolds its solar panels in orbit.](./assets/launch-3.svg?v=5d350e94)

**4 · Choose your first image of New Tashkent**

<details>
<summary>A · Stadium</summary>

![A stadium appears on bare ground between 2023 and 2025 at site CHG-0012.](./assets/launch-4-stadium.svg?v=50c24b5c)

</details>

<details>
<summary>B · Sports complex</summary>

![A cluster of blue roofs appears between 2023 and 2025 at site CHG-0009.](./assets/launch-4-complex.svg?v=68864040)

</details>

<details>
<summary>C · City block</summary>

![New building footprints appear between 2023 and 2025 at site CHG-0003.](./assets/launch-4-block.svg?v=948a9cfb)

</details>

[Find all three sites on the map](./assets/src/top-sites.geojson)

</details>
</details>
</details>

<details>
<summary>Inside the 3U CubeSat concept</summary>

[![Concept for a CubeSat with two folding solar arrays and a camera pointing at Earth.](./assets/cubesat.svg?v=7d9fa57a)](./assets/cubesat.stl)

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
<summary>GitHub activity and languages</summary>

![GitHub contribution history](https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=Abdulbosit1215&theme=github_dark)

<p align="center"><img src="https://github-profile-summary-cards.vercel.app/api/cards/productive-time?username=Abdulbosit1215&theme=github_dark&utcOffset=5" alt="Commits by hour in Tashkent" width="48%" /> <img src="https://github-profile-summary-cards.vercel.app/api/cards/most-commit-language?username=Abdulbosit1215&theme=github_dark" alt="Languages by commit count" width="48%" /></p>

</details>

---

Building a satellite, a machine or a tool for coding agents? [Say hello on X](https://x.com/Abdulbosit1215) · [Browse all my repositories](https://github.com/Abdulbosit1215?tab=repositories)
