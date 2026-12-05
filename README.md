<p align="center"><img src="press/banner_1600x400.png" alt="VOLTEDGE" width="100%"></p>

<p align="center"><b>ONE CUT · NO MERCY · NO END</b><br>
Endless, procedurally generated neon arcade action with a real CRT glow.</p>

<p align="center">
  <a href="../../releases/latest"><b>⬇ Download</b></a> ·
  <a href="https://advaithsajith.github.io/voltedge/play/"><b>▶ Play in browser</b></a> · <a href="https://advaithsajith.github.io/voltedge/"><b>Website</b></a> ·
  <b>itch.io</b>
</p>

---

You die in one hit. So does everyone else. Cut bullets back at whoever fired them, hook across the room, slow time to a crawl and chain kills into combos while the tube hums. Every room is new. Every run ends. Your initials go on the board.

| | |
|---|---|
| ![gameplay](press/02_gameplay.png) | ![volt strike](press/06_volt_strike.png) |
| ![level select](press/03_level_select.png) | ![skins](press/04_skins.png) |

## Features

- **Endless Run**: infinite procedurally generated rooms across 8 sectors (Neon Stacks, Underline Metro, Biodome 9, Data Vault, Skydeck, Sakura Grid, Solar Foundry, Frost Core), including open arena halls with floating platforms and jump pads. 3 lives, extra life every 5 rooms, room modifiers (LOW-G, BLACKOUT, OVERDRIVE) for bonus multipliers, and an arcade top-10 table with initials.
- **Daily Run**: one seeded run per day, the same rooms for everyone. Your best score for the day is saved.
- **Zen Mode** (bonus): no death, no clock, enemies that never fight back. Just flow.
- **Bosses** every 10th room: the WARDEN (charges, ground-slam shockwaves), HYDRA (gunship with a sweeping laser and drone escorts) and the HALCYON CORE (shielded, bullet rings, ceiling lasers). They return tougher after room 30.
- **Upgrades**: after every Endless or Daily room, pick 1 of 3 perks (double jump, ricochet, second wind, long hook and 8 more).
- **Extras and Ultimate mode**: replay the story, or enter the dev code to unlock cheats (god mode, infinite volt, all levels, boss rush...). Cheated runs never save scores.
- **Online leaderboard** (optional): WORLD and TODAY boards. See [docs/LEADERBOARD.md](docs/LEADERBOARD.md).
- **Story cutscenes**: a pixel-art intro and an ending told in animated still shots (replay them from STORY).
- **Level Select**: 30 fixed levels with par times and S/A/B/C ranks. Clear one to unlock the next.
- **10 unlockable skins**: earned by reaching deeper rooms, racking up kills and collecting S-ranks.
- **Arc Hook** grapple: zip to walls and ceilings, or hook an enemy and yank yourself in for the kill.
- **Volt Strike** finisher: fill the meter with stylish kills, then chain-teleport through everything on screen.
- **Overclock** slow-mo, bullet deflection, wall-jumps, dodge rolls, throwable items, doors that stun, exploding barrels, lasers and ceiling sentries.
- **Style scoring**: PARRY, HOOKED, BACKSTAB, BOOM, AIR, THROWN, STUNNED and VOLT kills, combos up to x8, and a D-to-SSS style rank that multiplies every kill. The last kill in a room plays a slow-mo kill cam.
- **Six enemy types**: gunners, bruisers, shield bulwarks, ceiling sentries, sniper drones and teleporting blinkers. Gold-crowned elites from room 8 react faster and are worth double.
- **CRT filter**: curved tube, scanlines, bloom, aperture grille and chroma fringe (press `V` to toggle).
- **Keyboard + mouse, any controller, and touch**, all fully supported.
- Fully procedural pixel art and synthwave soundtrack (Web Audio). No asset files: the whole game is one HTML file.

## Controls

| Action | Keyboard + mouse | Controller | Touch |
|---|---|---|---|
| Move | A / D | Left stick / D-pad | Left-side stick |
| Jump / wall-jump | W / Space | A | JUMP |
| Cut (deflects bullets) | Left click | X (right stick aims, else auto-aim) | CUT (auto-aim) |
| Dodge roll | Ctrl, or S + direction | B | ROLL |
| Arc Hook | Q | RB | HOOK |
| Overclock (slow-mo) | Shift / right click | RT / LT | OC (hold) |
| Volt Strike | F | LB | VOLT |
| Pick up / throw | E | Y | ITEM |
| Retry room · Pause | R · Esc | Select · Start | II |
| CRT filter · Sound | V · M | | |

## Builds

| Platform | How |
|---|---|
| Browser / itch.io | `web/` is the whole game. `tools/package.sh` → `dist/VOLTEDGE-web.zip` |
| macOS (universal) | `mac/build_mac.sh` → `dist/VOLTEDGE-mac.zip` (native WKWebView app, ~400 KB) |
| Windows / Linux | `cd desktop && npm install && npm run dist:win` (or `dist:linux`). Electron; builds fine from a Mac. |
| Android | `cd android && ./gradlew assembleRelease` (WebView app, needs JDK 17 + the Android SDK) |
| Everything | Push a tag `v1.2.3`: `.github/workflows/release.yml` builds every platform and attaches them to a GitHub Release (and pushes to itch.io when the `BUTLER_API_KEY` and `ITCH_TARGET` secrets are set). |
| Website | `.github/workflows/pages.yml` publishes `site/` with the playable game at `/play` (enable Pages → Source: GitHub Actions). |

Run locally: `python3 -m http.server -d web 8000` then open http://localhost:8000.

## Project layout

```
web/        the game (index.html) + PWA manifest, service worker, icons
site/       GitHub Pages landing page
mac/        native macOS shell (Swift) + build script
desktop/    Electron shell for Windows / Linux
android/    Android WebView shell (Gradle)
press/      screenshots, key art, itch.io cover, banner
tools/      icon generator, packaging script, screenshot helper
docs/       itch.io page kit
```

© 2026 VOLTEDGE. All rights reserved.
